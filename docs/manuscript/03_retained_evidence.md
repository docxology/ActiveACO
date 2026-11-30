# Retained descriptive evidence

The October record has six distinct graphs and eighteen observations.
The November audit reports six node-size and method cells, with three
graphs in each cell [@activeacoNovemberAudit2026]. At 12 nodes the methods
share graph identifiers `n12-g0000` through `n12-g0002`. At 24 nodes they
share `n24-g0000` through `n24-g0002`. The membership manifest qualifies
each identifier with the results digest so that unrelated runs cannot
share an evidence identity through a short graph name.

The table preserves the audit's means and sample standard deviations to
six decimal places. Each value describes one cell of the retained
demonstration.

| Nodes | Method | Graphs | Mean tour length | Sample SD |
| ---: | --- | ---: | ---: | ---: |
| 12 | Nearest neighbor | 3 | 21.147753 | 13.467915 |
| 12 | Basic ACO | 3 | 12.224308 | 16.864445 |
| 12 | AI-labelled elitist ACO | 3 | 12.598046 | 17.909119 |
| 24 | Nearest neighbor | 3 | 63.361899 | 43.826900 |
| 24 | Basic ACO | 3 | 65.867879 | 52.252219 |
| 24 | AI-labelled elitist ACO | 3 | 69.498958 | 55.227968 |

The audit retrieves the recorded producer source files by Git object,
checks their digests, and verifies the retained data. The reported
dispersion reflects variation among the three graphs in each cell.
Differences in these three-graph means warrant only descriptive
interpretation.
