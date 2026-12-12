# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Kauliah/shortest-path-blitz-20261212/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Kauliah/shortest-path-blitz-20261212/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A single-file Python 3 solver for batches of exact shortest-path queries on a
directed graph with non-negative integer weights (zero weights, self-loops and
parallel edges included). It reads the one case file in `/input` and writes one
answer per query to `/output`: the least total path weight, `0` when source and
target coincide, and `-1` when the target is unreachable. All arithmetic uses
Python's exact integers, so path totals far beyond 2^53 stay precise.

## Approach

- **One search per source, not per query.** Queries are grouped by their start
  node, so thousands of questions sharing a source are answered by a single
  Dijkstra run over a binary heap.
- **Early stop.** Targets are stamped in a marker array before each run; the
  search ends the moment the last asked-for target is settled instead of
  exploring the whole reachable region.
- **Two distance-array flavours.** With a handful of sources each run gets a
  fresh distance list, keeping the edge-relaxation loop as lean as possible.
  With many sources a single timestamped array is reused, so hundreds of
  small searches never pay to clear an N-sized list.
- **Cheap parsing and output.** The whole file is split and converted with
  `map(int, ...)` in C, edges are read through strided slices, and answers are
  joined in one pass. A graph with no edges is answered directly.

## Run

```sh
python3 main.py            # grading mode: /input/<id>.in -> /output/<id>.out
python3 main.py in out     # local mode: explicit input/output directories
```

Standard library only; no installation step.

<sub>Entered on [make.fun](https://make.fun/?ref=1807xzra&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
