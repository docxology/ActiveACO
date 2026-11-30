# Active ACO

This repository explores nearest-neighbor TSP, basic ant-colony optimization,
and a legacy AI-labelled elitist ACO heuristic. The scalar belief in the labelled
routine cancels when node-choice weights are normalized; its extra elitist
reinforcement is a confound. The label does not establish a distinct active-
inference mechanism or a measured advantage.

## Repository map

All commands in this README run from the repository root, because the modules
are flat top-level files (there is no package, `tests/` directory or `conftest.py`).

| Path | Role |
|------|------|
| `reproduce_comparison.py` | Seeded paired comparison; writes results and a producer receipt to a new directory |
| `evidence_validation.py` | Audits saved results and receipts without rerunning algorithms |
| `utils.py` | Graph generation and the nearest-neighbor, ACO and labelled elitist ACO routines |
| `main.py`, `visualization.py` | Legacy unseeded plotting workflow (needs the legacy extras) |
| `test_reproducible_comparison.py`, `test_evidence_validation.py` | Bounded software and evidence-accounting tests |
| `requirements.txt`, `requirements-legacy.txt` | Unpinned dependency lists for the seeded and legacy paths |
| `evidence/` | Retained saved results, receipts and the reviewed audit; do not edit |
| `Figures_*/` | Archived legacy outputs; not regenerated |
| `Archive/` | Historical script retained for provenance |
| `PAPER_REVISION.md`, `PUBLICATION_REVIEW.md`, `ToDo.md` | Paper-claim status, review notes and open work items |

Python: the tests in this README were run on CPython 3.12 and 3.13 in fresh
environments built from `requirements-legacy.txt`. Other versions are untested
here. The retained October receipt records Python 3.12.13 only as history.

## Bounded seeded comparison

Use an isolated environment. The seeded path needs only NumPy, SciPy, pandas,
matplotlib and pytest (`requirements.txt`); it does not need seaborn or tabulate.
The legacy plotting path (`main.py`, `visualization.py`) additionally imports
seaborn and calls `DataFrame.to_markdown()`, which needs tabulate
(`requirements-legacy.txt` adds both). The `import main` check and the full
test suite need the legacy extras. The requirement files are unpinned: they do
not reproduce the Python 3.12.13 environment recorded in the retained October
producer receipt, and a new environment must not replace that historical one.

Create the environment on the GitVault volume (adjust the paths to your own
checkout and environment locations; run from the repository root):

```sh
export UV_CACHE_DIR=/Volumes/GitVault/Local/uvcache
export TMPDIR=/Volumes/GitVault/Local/tmp/activeaco
export UV_LINK_MODE=copy
mkdir -p "$TMPDIR"
uv venv --python 3.12 /Volumes/GitVault/Local/environments/activeaco/venv
uv pip install --python /Volumes/GitVault/Local/environments/activeaco/venv/bin/python \
  -r requirements-legacy.txt
```

Use `-r requirements.txt` instead for the seeded path alone. Before source work,
confirm that `sys.prefix` and `sys.base_prefix` of the interpreter both resolve
on the external volume.

From a clean committed source checkout, choose a new external output directory.
Both commands reserve the directory exclusively and publish the result files before
the completion record (`receipt.json` for comparison and `membership.json` for
audit). If publication is interrupted, inspect the incomplete directory and use
a fresh destination for the next run:

```sh
python reproduce_comparison.py --nodes 12 24 --graphs 3 --seed 20261019 \
  --ants 3 --iterations 5 --output-dir /new/external/comparison
```

This is a small paired execution demonstration, not a reconstruction of the
paper's historical Table 1 or a significance, superiority or timing study.
Raw matrices, seeds, tours, independent scores and exact graph memberships are
retained. New results declare the protocol, method set and parameters. A
commit-bound producer receipt requires a clean source checkout.

When imported, `run_comparison(nodes, graphs, seed, ants, iterations)` restores
the caller's Python and NumPy global random-generator states after success or
failure. This is a serial-use guarantee: the comparison still uses those global
generators while active, so concurrent RNG consumers require separate processes.
Method seeds, returned result fields and the retained historical evidence are
unchanged.

## Audit existing saved evidence without rerunning algorithms

```sh
python evidence_validation.py \
  --results evidence/2026-10-19-comparison/results.json \
  --receipt evidence/2026-10-19-comparison/receipt.json \
  --output-dir /new/external/evidence-audit
```

Omit `--output-dir` for validation only. No network or optimizer execution is
needed. The validator checks matrix structure and hashes, complete paired
membership, method seeds, tours, scores, means and sample standard deviations.
It verifies producer file hashes at the receipt's exact Git commit and refuses
missing objects or mismatches. It does not require those historical hashes to
match today's source. The exporter is identified separately in `membership.json`.
Graph IDs are qualified by the results hash to avoid cross-run ambiguity.

The reviewed [saved-run audit](evidence/2026-11-05-audit/table.md) reports three
graphs per node-size/method cell, six distinct graphs and eighteen observations.
The original [October evidence](evidence/2026-10-19-comparison/README.md) is
preserved. See [PAPER_REVISION.md](PAPER_REVISION.md) for unresolved paper claims.

## Legacy outputs and verification

`main.py`, `visualization.py` and `Figures_*` retain the historical unseeded
plotting workflow. Its expensive default sweep now requires explicit
`--legacy-unseeded` opt-in. Its archived captions and unpaired statistical
procedures are not the seeded protocol and do not resolve the paper denominator.
Do not run that sweep as a smoke test.

```sh
python -m pytest -q test_reproducible_comparison.py test_evidence_validation.py
```

The bounded tests establish software/evidence-accounting behavior only. Any
larger study needs a declared design, retained failures and observations, an
appropriate paired analysis and separately reviewed scientific interpretation.
The arXiv record and original upstream remain separate publication authorities.
