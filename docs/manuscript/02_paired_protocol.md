# Paired comparison protocol

The retained October receipt records node counts of 12 and 24, three
graphs at each size, seed 20261019, three ants, and five iterations
[@activeacoOctoberRun2026]. For every graph the producer stored its
identifier, seed, and full distance matrix. The matrix digest uses a
canonical little-endian float64 representation. Each method then ran on
that same identified matrix, with its recorded method seed, tour, and
tour length. The saved result preserves complete per-graph observations
alongside the aggregates.

The saved-evidence validator checks matrix shape, symmetry, zero diagonal,
finite entries, positive off-diagonal weights, and the canonical digest.
It requires every expected graph and method exactly once in the
observation roster. It also recomputes tour lengths and compares means
and sample standard deviations with the stored summaries. A singleton
cell has no estimate of sample standard deviation.

The current comparison routine restores its caller's Python and NumPy
global random-generator states after success or failure. It still uses
those generators during execution. Use separate processes for concurrent
experiments so each has its own generator state. The retained producer
records its historical runtime. New executions carry their own source,
parameters, and dependency identity.
