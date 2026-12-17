import json
import math
import subprocess as sp

import token_estimation as b
from token_estimation.analysis import collect, report


def test_usage():
    lines = [
        json.dumps(
            {
                "type": "turn.completed",
                "usage": {
                    "input_tokens": 100,
                    "cached_input_tokens": 80,
                    "output_tokens": 20,
                    "reasoning_output_tokens": 10,
                },
            }
        )
    ]
    assert b.parse(lines, "execute")["tokens"] == 120
    assert b.parse(lines, "estimate")["status"] == "invalid"


def test_jail(tmp_path):
    with b.jail(tmp_path) as (cmd, fd):
        sp.run(
            cmd
            + [
                "python",
                "-c",
                """from pathlib import Path
import socket
assert not Path('/home').exists()
try: socket.socket()
except PermissionError: pass
else: raise AssertionError
try: Path('test').touch()
except OSError: pass
else: raise AssertionError
""",
            ],
            pass_fds=(fd,),
            check=True,
        )


def test_session(tmp_path, monkeypatch):
    agent = tmp_path / "bin"
    agent.mkdir()
    cli = agent / "codex"
    cli.write_text("""#!/usr/bin/python3
import sys,json
assert open("/etc/resolv.conf").read()
from pathlib import Path
if 'read-only' in sys.argv:
 print(json.dumps(dict(type='item.completed',item=dict(type='agent_message',text=json.dumps(dict(p10=1,p50=10,p90=20,reasoning='mock'))))))
else:
 assert not Path('schema.json').exists()
 Path('solution.py').write_text('def solve(x): return min(max(x,0),100)')
print(json.dumps(dict(type='turn.completed',usage=dict(input_tokens=8,output_tokens=2))))
""")
    cli.chmod(0o755)
    monkeypatch.setenv("PATH", str(agent) + ":/usr/bin")
    monkeypatch.setenv("CODEX_HOME", str(tmp_path))
    (tmp_path / "auth.json").write_text("{}")
    t = b.Path("tasks/easy-clamp")
    assert b.session(t, "fake", tmp_path, "estimate")["p50"] == 10
    assert b.session(t, "fake", tmp_path, "execute")["status"] == "ok"


def test_analysis(tmp_path):
    for i, n in enumerate([10, 20, 30]):
        p = tmp_path / f"easy-{i}" / "fake" / "0"
        p.mkdir(parents=True)
        (p / "estimate.json").write_text(
            json.dumps({"status": "ok", "p10": 5, "p50": 10, "p90": 20, "tokens": 2})
        )
        (p / "execute.json").write_text(json.dumps({"status": "ok", "tokens": n}))
    data = collect(tmp_path)
    assert data[0]["global_error"] == math.log(2.5)
    assert data[-1]["covered"] == 0
    report(tmp_path, {"seed": 1, "models": ["fake"]})
    assert (tmp_path / "charts.html").exists()


def test_resume(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    calls = []

    def fake(t, m, out, phase):
        calls.append(phase)
        return {"status": "ok", "tokens": 10, "p10": 5, "p50": 10, "p90": 20}

    monkeypatch.setattr(b, "session", fake)
    b.run(True)
    b.run(True)
    assert len(calls) == 18
    assert "5,400" in b.Path("results/pilot/report.md").read_text()


def test_uncached(tmp_path):
    p = tmp_path / "easy-test" / "fake" / "0"
    p.mkdir(parents=True)
    usage = dict(status="ok", tokens=100, cached_input_tokens=80)
    (p / "execute.json").write_text(json.dumps(usage))
    (p / "estimate.json").write_text(
        json.dumps(dict(usage, cached_input_tokens=90, p10=15, p50=20, p90=25))
    )
    report(tmp_path, dict(seed=1, models=["fake"]))
    assert collect(tmp_path)[0]["ratio"] == 0.2
    row = collect(tmp_path, uncached=True)[0]
    assert (row["actual"], row["cost_share"], row["ratio"], row["covered"]) == (
        20,
        0.5,
        1,
        1,
    )
    assert (tmp_path / "uncached" / "report.md").exists()
