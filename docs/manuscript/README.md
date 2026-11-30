# ActiveACO manuscript source

The numbered sections document the retained October 2026 demonstration and its
saved-evidence audit. [The paper correction](../../PAPER_REVISION.md) and
[publication review](../../PUBLICATION_REVIEW.md) state the source and
publication boundaries. The [retained run](../../evidence/2026-10-19-comparison/README.md)
and [dated audit](../../evidence/2026-11-05-audit/README.md) identify the data,
receipt, and descriptive table.

`config.yaml` declares PDF and HTML. `references.bib` preserves the author
names from the original arXiv record and separately cites the repository evidence.
The manuscript is a working technical note from the fork.

## Recheck the evidence

From the repository root, with the historical Git objects present, run the
standard-library validator.

```sh
python evidence_validation.py \
  --results evidence/2026-10-19-comparison/results.json \
  --receipt evidence/2026-10-19-comparison/receipt.json
```

The exact historical producer is
`0fbd73409db9940200427827b5e8eb235db02ed1`. The audit records the validator
separately from the producer and its recorded environment.

## Prepare a reader build

Use a private, clean manuscript-bearing checkout named `ActiveACO` and the
[signed Template preparation revision](https://github.com/docxology/template/commit/2ed389d4d6d33a63914fe2cfe78d1a54dda98464).
The runner needs Git, uv, the Python pinned in Template, Pandoc, XeLaTeX,
and the compatible tools described in the [pinned setup guide](https://github.com/docxology/template/blob/2ed389d4d6d33a63914fe2cfe78d1a54dda98464/docs/guides/startup-and-setup.md).
The renderer and the source checkout should be separate.

Set `activeaco_checkout` to the absolute path of that source checkout.
From the pinned Template checkout, register a new working-project slot.

```sh
uv sync --locked
mkdir -p projects/working
ln -s "$activeaco_checkout" projects/working/ActiveACO
uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/ActiveACO
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/ActiveACO
```

Read the combined PDF, `output/web/index.html`, and the validation and
provenance reports in the private ActiveACO checkout. The tracked
`retained_claim_ledger.yaml` binds numeric claims to the original result
and receipt fields and records their source digests. Keep the original
evidence files at their recorded paths in the source checkout. Verify the six table
rows, source and citation links, and both configured formats. For each
reader build, record the manuscript commit, Template pin, and output
digests in the render receipt. The tracked manuscript sources and retained evidence have
separate provenance.
