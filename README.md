# minimum-vertex-cover-20261214

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/taufan98/minimum-vertex-cover-20261214/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/taufan98/minimum-vertex-cover-20261214/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

An exact minimum vertex cover solver in pure Python, an entry for
[Minimum Vertex Cover: Fast Exact Graph Kernel](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
on make.fun. It reads a batch of up to 64 undirected graphs of up to 40
vertices from `/input/<id>.in` and writes the exact minimum vertex cover
size of each graph, one integer per line, to `/output/<id>.out`. Least CPU
among the entries that answer every graph exactly wins.

## How it works

Graphs are held as integer bitmasks. Each graph is first split into its
connected components, which are solved apart, so disjoint unions and
isolated vertices cost almost nothing. A component is then solved by
whichever exact search suits its density:

- sparse components (average degree below 4): a maximum independent set
  branch and bound — every vertex of degree at most 1 joins the
  independent set, otherwise the search branches on a vertex of maximum
  degree, taking it or leaving it out;
- denser components: a maximum clique search on the complement graph,
  bitmask branch and bound with a greedy colouring bound (BBMC), seeded
  with a greedy clique lower bound and, for the sparser of these,
  vertices reordered by degree so the colouring bites sooner.

The minimum vertex cover is the vertices outside a maximum independent
set (equivalently, outside a maximum clique of the complement), so both
searches answer the same exact size. Repeated edges are absorbed by the
bitmasks; the program is deterministic and uses only the standard
library, with no network.

## Run it

```sh
mkdir -p in out
# put a batch file in in/, e.g. in/case.in, then:
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/case.out
```

Python 3.13, standard library only, no install and no build step. In
grading, `main.py` runs once per test case, reading the one file in
`/input` and writing the matching file in `/output`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=tv86zvxh&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
