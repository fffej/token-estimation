# Forecasting Codex token use

From the project root on Linux use uv with a system Python 3.12+ installed in /usr, Bubblewrap with user namespaces, libseccomp.so.2 and a logged-in Codex CLI (native binary or npm Linux distribution). The live host must allow Codex API connections. Use a dedicated benchmark account and disposable host. Each session gets a temporary copy of auth.json and ignores user config. Credential refreshes in that copy do not persist.

```sh
uv sync --python /usr/bin/python3
uv run python -m pytest -q
uv run token-estimation validate
uv run token-estimation pilot
uv run token-estimation analyse --pilot
uv run token-estimation run
uv run token-estimation analyse
```

Review the pilot before committing to the 540-session full run. Confirm that all three models can run tools, usage fields match the installed CLI, and the projected total in results/pilot/report.md is affordable. The pilot uses mask, merge and deps once per model. Keep the suite and prompts fixed across experiments. Difficulty is assigned by design. These are single-function exercises with a starter that handles one example, so findings may differ for production codebases.

Each shuffled trial pairs an independent read-only forecast with a fresh writable implementation. Codex enforces its shell network policy. Bubblewrap limits filesystem visibility and grading additionally denies sockets via seccomp. Only solution.py is graded against pristine public and hidden tests. Use python -m pytest inside task workspaces. Hidden tests sample the specified behavior and cannot prove correctness.

Results live under results/{pilot,full}/TASK/MODEL/REPETITION. Each phase saves raw events, stderr and a JSON summary including elapsed seconds. The execution directory also holds a solution diff and test output when available. Keep raw logs private. Infrastructure failures stop the run and leave a diagnostic. Repeating the command retries unfinished phases, overwriting their logs. Completed phases including invalid predictions, test failures and timeouts are retained. Move old results aside before changing configuration, code or tasks.

Analysis reads completed pairs and writes trials.csv, report.md and standalone charts.html. Horizontal position in the scatter plot is actual usage, vertical is forecast. Hover for trial details. One completed turn contributes input plus output, with cached and reasoning subsets already included. Timeouts have no final usage. Accuracy uses passing trials with valid predictions. Baselines use successful runs on other tasks for the same model. Bootstrap intervals resample shared tasks with replacement, retaining scored repetitions within each task. Negative differences favor the first method. A comparison mixes forecasting skill with how variable each model's own implementation costs are. Pilot intervals are exploratory.

Each analysis also writes uncached/report.md, trials.csv and charts.html under the uncached subdirectory. This sensitivity analysis keeps the original total-token forecasts and subtracts cached input from measured usage in each phase.
