# Source corrections and limits

The historical methods section and Table 1 describe different graph and
sample designs. The available record lacks a binding from Table 1's
columns to their original per-graph observations, run settings, and
aggregation receipt [@activeacoPublicationReview2026]. Its denominator
therefore remains unresolved. Recovery would require those original
inputs, observations, method settings, and a traceable table build.

The fork corrected tour scoring and graph generation
[@activeacoCorrection2026]. The labelled heuristic returned a closed
tour while its scorer added another closing self-edge. Nonzero diagonal
weights could therefore affect the distance. The shared scorer now
normalizes open and closed representations and counts each Hamiltonian
edge once. The generator preserves symmetry and resets the diagonal
after scaling. Archived values remain historical records.

In the AI-labelled heuristic a common scalar belief multiplies every
candidate node weight before normalization. For a nonzero scalar and
valid weights, it cancels in the normalized probabilities. The heuristic
also uses elitist reinforcement, which differs from the basic ACO
configuration. The retained experiment supports descriptions of the
implemented heuristics and their observed tours. A causal claim about
active inference, a performance claim, or a significance test would
require a separately specified method and study.
