# Reproduction and provenance

The original results and receipt remain the authority for the October
demonstration [@activeacoOctoberRun2026]. The original results digest is

```text
74423dd07c8367947554467f2f2c67910e7e9879ff1cad7e6426f3250d67349c
```

The original receipt digest is

```text
8827e606c35d409dbaea374829596a7e4cfcb965d41c7ea1fa86db1468fd7895
```

The receipt names producer commit
`0fbd73409db9940200427827b5e8eb235db02ed1` and records CPython `3.12.13`.
The later audit binds the validator file and its Python `3.11.17` environment
separately [@activeacoNovemberAudit2026]. Presence of the exact historical Git
objects is part of saved-evidence validation. The implementation behavior
described here was checked against the fork's signed source revision
`0141b4c8d7896bb67accbda2095ef58d507061bc`.

From the repository root, the read-only validation command is

```sh
python evidence_validation.py \
  --results evidence/2026-10-19-comparison/results.json \
  --receipt evidence/2026-10-19-comparison/receipt.json
```

To execute a new comparison from a clean committed source checkout, use
the seeded dependencies and choose a new external destination. This
command uses the same stated parameters and creates a separate receipt.

```sh
python reproduce_comparison.py --nodes 12 24 --graphs 3 --seed 20261019 \
  --ants 3 --iterations 5 --output-dir /new/external/comparison
```

The requirements at revision `0141b4c8d7896bb67accbda2095ef58d507061bc`
left versions open. Revision `06fbe0819ba239e60aa1d2c84701da8fdcc38b72`
pinned direct dependencies and moved the tests into `tests/`. The NumPy,
SciPy and pandas pins differ from the October producer receipt. For the
current checkout, install `requirements-legacy.txt` and run the software
tests from the repository root with the `Agg` backend.

```sh
MPLBACKEND=Agg python -m pytest -q tests/
```

The manuscript source declares PDF and HTML and identifies an exact
Template preparation revision [@templatePreparation2026]. For each
reader build, record the actual manuscript commit, renderer, stage
results, and output hashes. The build receipt describes the rendered
reader. The retained evidence audit describes the original result bytes
and their accounting.
