import argparse
import ctypes as C
import difflib
import json
import os
import random
import shutil
import signal
import subprocess as sp
import tempfile
import time
import tomllib
from contextlib import contextmanager
from pathlib import Path

root = Path.cwd()
config = tomllib.loads(Path("experiment.toml").read_text())
tasks = sorted(Path("tasks").glob("*-*"))


@contextmanager
def jail(work, readonly=True, agent=False):
    with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryFile() as rules:
        cmd = [
            "bwrap",
            "--die-with-parent",
            "--unshare-pid",
            "--clearenv",
            "--ro-bind",
            "/usr",
            "/usr",
            "--proc",
            "/proc",
            "--dev",
            "/dev",
            "--tmpfs",
            "/tmp",
            "--ro-bind",
            str(root / ".venv"),
            "/env",
            "--ro-bind" if readonly else "--bind",
            str(work),
            "/work",
            "--chdir",
            "/work",
            "--setenv",
            "HOME",
            "/tmp",
            "--setenv",
            "PATH",
            "/env/bin:/usr/bin",
            "--setenv",
            "PYTHONDONTWRITEBYTECODE",
            "1",
        ]
        for d in ["bin", "lib", "lib64", "sbin"]:
            cmd += ["--symlink", "usr/" + d, "/" + d]
        if agent:
            binary = Path(shutil.which("codex")).resolve()
            if binary.suffix == ".js":
                binary = next(
                    binary.parents[1].glob(
                        "node_modules/@openai/codex-linux-*/vendor/*/bin/codex"
                    )
                )
            auth = Path(os.getenv("CODEX_HOME", Path.home() / ".codex")) / "auth.json"
            shutil.copy(auth, Path(tmp) / "auth.json")
            cmd += [
                "--ro-bind",
                "/etc",
                "/etc",
                "--ro-bind",
                str(binary.parent),
                "/cli",
                "--bind",
                tmp,
                "/state",
                "--setenv",
                "CODEX_HOME",
                "/state",
            ]
            # WSL and systemd-resolved keep the resolver outside /etc.
            resolver = Path("/etc/resolv.conf").resolve(strict=True)
            if not resolver.is_relative_to("/etc"):
                cmd += ["--ro-bind", str(resolver), str(resolver)]
        else:
            lib = C.CDLL("libseccomp.so.2")
            lib.seccomp_init.restype = C.c_void_p
            ctx = C.c_void_p(lib.seccomp_init(0x7FFF0000))
            for name in [b"socket", b"io_uring_setup"]:
                if lib.seccomp_rule_add(
                    ctx, 0x50001, lib.seccomp_syscall_resolve_name(name), 0
                ):
                    raise RuntimeError("filter")
            if lib.seccomp_export_bpf(ctx, rules.fileno()):
                raise RuntimeError("filter")
            lib.seccomp_release(ctx)
            rules.seek(0)
            cmd += ["--seccomp", str(rules.fileno())]
        yield cmd, rules.fileno()


def grade(t, solution):
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp)
        if solution.is_symlink() or not solution.is_file():
            return False, "missing solution"
        for f in [
            solution,
            t / "test_public.py",
            Path("hidden_tests", t.name, "test_private.py"),
        ]:
            shutil.copy(f, p / ("solution.py" if f == solution else f.name))
        with jail(p) as (cmd, fd):
            try:
                r = sp.run(
                    cmd + ["python", "-m", "pytest", "-p", "no:cacheprovider", "-q"],
                    pass_fds=(fd,),
                    check=False,
                    capture_output=True,
                    text=True,
                    timeout=15,
                )
            except KeyboardInterrupt:
                if p.poll() is None:
                    os.killpg(p.pid, signal.SIGKILL)
                    p.wait()
                raise
            except sp.TimeoutExpired:
                return False, "grade timeout"
            if r.returncode not in (0, 1) and "ERROR collecting" not in r.stdout:
                raise RuntimeError(r.stderr + r.stdout)
            return r.returncode == 0, r.stdout


def validate():
    for t in tasks:
        ok, msg = grade(t, t / "solution.py")
        if ok or "FAILED test_private.py" not in msg or "FAILED test_public.py" in msg:
            raise ValueError(t, msg)
        ok, msg = grade(t, Path("hidden_tests", t.name, "reference.py"))
        if not ok:
            raise ValueError(t, msg)
    print("Validated", len(tasks))


def parse(lines, phase):
    events = [json.loads(l) for l in lines]
    usages = [e["usage"] for e in events if e["type"] == "turn.completed"]
    if len(usages) != 1:
        raise RuntimeError("Expected one completed Codex turn, inspect log")
    u = usages[0]
    result = dict(tokens=u["input_tokens"] + u["output_tokens"], **u)
    if phase == "estimate":
        try:
            a = json.loads(
                [
                    e["item"]["text"]
                    for e in events
                    if e.get("item", {}).get("type") == "agent_message"
                    and e["type"] == "item.completed"
                ][-1]
            )
            keys = ["p10", "p50", "p90"]
            if (
                not all(type(a[k]) is int for k in keys)
                or not 0 < a["p10"] <= a["p50"] <= a["p90"]
            ):
                raise ValueError
            result.update({k: a[k] for k in keys}, reasoning=str(a["reasoning"]))
        except (IndexError, KeyError, TypeError, ValueError):
            result["status"] = "invalid"
    return result


def session(t, m, out, phase):
    dest = out / phase
    dest.mkdir(exist_ok=True)
    row = {"status": "ok"}
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "repo"
        shutil.copytree(t, work)
        args = [
            "/cli/codex",
            "exec",
            "--json",
            "--ephemeral",
            "--ignore-user-config",
            "--skip-git-repo-check",
            "-m",
            m,
            "-c",
            'model_reasoning_effort="medium"',
            "--sandbox",
            "read-only" if phase == "estimate" else "workspace-write",
        ]
        if phase == "estimate":
            props = {k: {"type": "integer"} for k in ["p10", "p50", "p90"]}
            props["reasoning"] = {"type": "string"}
            (work / "schema.json").write_text(
                json.dumps(
                    {
                        "type": "object",
                        "properties": props,
                        "required": list(props),
                        "additionalProperties": False,
                    }
                )
            )
            args += ["--output-schema", "schema.json"]
        prompt = Path("prompts", phase).read_text() + "\n" + (t / "TASK.md").read_text()
        start = time.monotonic()
        log = dest / "events.jsonl"
        with (
            jail(work, phase == "estimate", True) as (cmd, _),
            log.open("w") as f,
            (dest / "stderr").open("w") as err,
        ):
            p = sp.Popen(
                cmd + args + [prompt],
                stdout=f,
                stderr=err,
                start_new_session=True,
                stdin=sp.DEVNULL,
            )
            try:
                p.wait(timeout=config[phase + "_seconds"])
            except KeyboardInterrupt:
                if p.poll() is None:
                    os.killpg(p.pid, signal.SIGKILL)
                    p.wait()
                raise
            except sp.TimeoutExpired:
                os.killpg(p.pid, signal.SIGKILL)
                p.wait()
                row["status"] = "timeout"
        row["seconds"] = time.monotonic() - start
        if row["status"] == "ok":
            if p.returncode:
                last = log.read_text(errors="replace").splitlines()[-1:]
                detail = last[0][:400] if last else f"exit {p.returncode}"
                raise RuntimeError(f"Codex failed ({detail}). See {dest}/stderr and events.jsonl")
            row.update(parse(log.read_text().splitlines(), phase))
        if phase == "execute":
            sol = work / "solution.py"
            if sol.is_file() and not sol.is_symlink():
                (dest / "solution.diff").write_text(
                    "".join(
                        difflib.unified_diff(
                            (t / "solution.py").read_text().splitlines(True),
                            sol.read_text(errors="replace").splitlines(True),
                            "a/solution.py",
                            "b/solution.py",
                        )
                    )
                )
            if row["status"] == "ok":
                ok, msg = grade(t, sol)
                (dest / "pytest.txt").write_text(msg)
                if not ok:
                    row["status"] = "failed"
    return row


def run(pilot):
    selected = (
        [Path("tasks", s) for s in ["easy-mask", "medium-merge", "hard-deps"]]
        if pilot
        else tasks
    )
    jobs = [
        (t, m, i)
        for t in selected
        for m in config["models"]
        for i in range(1 if pilot else config["repeats"])
    ]
    random.Random(config["seed"]).shuffle(jobs)
    base = Path("results", "pilot" if pilot else "full")
    for t, m, i in jobs:
        out = base / t.name / m / str(i)
        out.mkdir(parents=True, exist_ok=True)
        for phase in ("estimate", "execute"):
            f = out / (phase + ".json")
            if f.exists():
                continue
            print(out, phase, flush=True)
            try:
                r = session(t, m, out, phase)
            except Exception as exc:
                (out / "infra_error.txt").write_text(repr(exc))
                raise
            f.with_suffix(".tmp").write_text(json.dumps(r))
            f.with_suffix(".tmp").replace(f)
    from .analysis import report

    report(base, config)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["validate", "pilot", "run", "analyse"])
    parser.add_argument("--pilot", action="store_true")
    args = parser.parse_args()
    if args.action == "validate":
        validate()
    elif args.action == "analyse":
        from .analysis import report

        report(Path("results", "pilot" if args.pilot else "full"), config)
    else:
        run(args.action == "pilot")
