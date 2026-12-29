# Active ACO

This repository explores nearest-neighbor TSP, basic ant-colony optimization,
and a legacy AI-labelled elitist ACO heuristic. The scalar belief in the labelled
routine cancels when node-choice weights are normalized; its extra elitist
reinforcement is a confound. The label does not establish a distinct active-
inference mechanism or a measured advantage.

[Documentation](docs/README.md)

## Repository map

All commands in this README run from the repository root. The analysis modules
are flat top-level files, and the test suite lives under `tests/` with a
`conftest.py` that adds the repository root to `sys.path`.

| Path | Role |
|------|------|
| `reproduce_comparison.py` | Seeded paired comparison; writes results and a producer receipt to a new directory |
| `evidence_validation.py` | Audits saved results and receipts without rerunning algorithms |
| `utils.py` | Graph generation and the nearest-neighbor, ACO and labelled elitist ACO routines |
| `main.py`, `visualization.py` | Legacy unseeded plotting workflow (needs the legacy extras) |
| [`tests/`](tests/) | Bounded software and evidence-accounting tests |
| `requirements.txt`, `requirements-legacy.txt` | Exact direct dependency pins for the seeded and legacy paths |
| `evidence/` | Retained saved results, receipts and the reviewed audit; do not edit |
| `Figures_*/` | Archived legacy outputs; not regenerated |
| `Archive/` | Historical script retained for provenance |
| `PAPER_REVISION.md`, `PUBLICATION_REVIEW.md`, `ToDo.md` | Paper-claim status, review notes and open work items |

Earlier contributor checks ran on CPython 3.12 and 3.13 in fresh environments
built from `requirements-legacy.txt`. The [current test workflow](.github/workflows/tests.yml)
lists the Python versions it targets.

## Bounded seeded comparison

Use an isolated environment. The seeded path needs only NumPy, SciPy, pandas,
matplotlib and pytest (`requirements.txt`); it does not need seaborn or tabulate.
The legacy plotting path (`main.py`, `visualization.py`) additionally imports
seaborn and calls `DataFrame.to_markdown()`, which needs tabulate
(`requirements-legacy.txt` adds both). The `import main` check and the full
test suite need the legacy extras. Both requirement files pin exact versions
of their direct dependencies. The current NumPy, SciPy and pandas pins differ
from the [October producer receipt](evidence/2026-10-19-comparison/receipt.json)
for CPython 3.12.13. For example, the current file pins NumPy 2.5.5 and the
receipt records NumPy 1.26.4. Keep new environments and receipts separate.

Create an isolated environment (change `ENV_DIR` and `UV_CACHE_DIR` to locations of
your choice; run from the repository root):

```sh
export ENV_DIR="$HOME/.venvs/activeaco"
export UV_CACHE_DIR="$HOME/.cache/uv"
uv venv --python 3.12 "$ENV_DIR"
uv pip install --python "$ENV_DIR/bin/python" -r requirements-legacy.txt
. "$ENV_DIR/bin/activate"
```

Use `-r requirements.txt` instead for the seeded path alone.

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

### Graph-family provenance option (schema 3.0)

`utils.generate_random_graphs` draws each graph's weight family (uniform, normal,
exponential or lognormal) at random and, by default, the seeded comparison above
keeps no record of which family a graph came from. The opt-in
`--graph-family-design` option starts a separate, versioned protocol
(`seeded-paired-tsp-v3-family-provenance`, schema 3.0) that retains this for
every graph:

```sh
python reproduce_comparison.py --nodes 12 24 --graphs 4 --seed 20261019 \
  --ants 3 --iterations 5 --graph-family-design balanced \
  --output-dir /new/external/comparison-families
```

- `balanced` assigns the four families in the fixed order uniform, normal,
  exponential, lognormal across each node size's graphs (the graph count must
  be divisible by four).
- A family name fixes one family for every graph.
- `sampled` keeps the historical random draw but records its outcome; its
  matrices equal the unlabelled run for the same inputs.

Each saved graph carries `family` and `generation` (the sampled family
parameters, the edge-retention probability and the scale factor), and each
summary row carries `family_counts`. The validator rejects a missing, unknown or
altered label, generation settings that do not belong to the labelled family
or fall outside its sampling range, a label that contradicts the declared
design, and counts that disagree with the graph records. Omitting the option
reproduces the schema 2.0 protocol unchanged; schema 1.0 and 2.0 evidence stays
valid and is never given inferred labels. The option is tooling only: it
retains and checks provenance and supports no comparison of families or methods
by itself.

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
Do not run that sweep as a smoke test. Run the bounded suite from the repository
root with the legacy extras installed and the producer commits available in Git
history.

```sh
python -m pytest -q tests/
```

The bounded tests establish software/evidence-accounting behavior only. Any
larger study needs a declared design, retained failures and observations, an
appropriate paired analysis and separately reviewed scientific interpretation.
The arXiv record and original upstream remain separate publication authorities.

## License

Released under the MIT License; see [LICENSE](LICENSE). This fork preserves the
original paper and upstream repository attribution.

## Repository compliance pointers

- Citation: [CITATION.cff](CITATION.cff) and the documentation in [docs/README.md](docs/README.md).
