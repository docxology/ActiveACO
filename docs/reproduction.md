# Reproduce the comparison and audit evidence

Run the commands from the root of a clean, committed checkout with complete Git history. The evidence validator reads producer files at the revision listed in each receipt.

## Set up the software

CPython 3.12 matches [the test workflow](../.github/workflows/tests.yml). These commands create an isolated environment for the seeded comparison.

```sh
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.txt
```

Use [the full dependency list](../requirements-legacy.txt) for the contributor tests. It adds Seaborn and tabulate. Both requirement files pin their direct dependencies. The NumPy, SciPy and pandas pins differ from the [October producer receipt](../evidence/2026-10-19-comparison/receipt.json), which records the historical CPython 3.12.13 environment.

The [test workflow](../.github/workflows/tests.yml) uses uv 0.14.0 to check
[uv.lock](../uv.lock) against [pyproject.toml](../pyproject.toml). After changing
dependencies, run `uv lock` and review the lockfile diff with the manifest.
Run `uv lock --check --offline --no-python-downloads --no-build` to verify the result.

## Run a bounded comparison

Reserve a new external location. The comparison command creates the absent child directory and writes its receipt last.

```sh
ACO_RUN_PARENT="$(mktemp -d)"
ACO_RUN_PARENT="$(cd "$ACO_RUN_PARENT" && pwd -P)"
.venv/bin/python reproduce_comparison.py --nodes 12 24 --graphs 3 \
  --seed 20261019 --ants 3 --iterations 5 \
  --output-dir "$ACO_RUN_PARENT/comparison"
```

The run saves `results.json` and `receipt.json`. Each of the three methods runs on the same graphs appropriate to its node size. The results retain graph identifiers, matrices, method seeds, tours, independently checked scores, and the membership of every summary. The receipt's `runtime` block records the Python version, host platform (`platform`, `system`, `machine` and `release`) and dependency versions because generated matrices can differ in the last floating-point bit across architectures. Use a new child directory for each execution.

To retain each graph's weight family, add `--graph-family-design balanced` (or `sampled`, or one family name) and a graph count divisible by four for `balanced`. This writes schema 3.0, which adds `family` and `generation` to each graph and `family_counts` to each summary row; omit the option for the unlabelled schema 2.0 run. The audit command below validates either schema and never infers labels for older runs.

## Audit the retained comparison

Run this command to check the [saved October inputs](../evidence/2026-10-19-comparison/README.md).

```sh
.venv/bin/python evidence_validation.py \
  --results evidence/2026-10-19-comparison/results.json \
  --receipt evidence/2026-10-19-comparison/receipt.json
```

The command verifies retained data and producer hashes using Git history. It runs without network access. To export the descriptive table, run it with `--output-dir` pointing to a new external directory. The exporter writes its membership manifest last. See the [reviewed audit](../evidence/2026-11-05-audit/table.md) for the retained sample and the [source correction](../PAPER_REVISION.md) for interpretation.

## Run the contributor tests

```sh
uv pip install --python .venv/bin/python -r requirements-legacy.txt
MPLBACKEND=Agg .venv/bin/python -m pytest -q tests/
```

The suite checks seeded execution, evidence validation, and the bounded descriptive entry-point behavior. [Hosted workflow](../.github/workflows/tests.yml)
