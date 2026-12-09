# shortest-path-blitz-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/kerry2803/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/kerry2803/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 stdlib solver for make.fun's Shortest Path Blitz. It reads one case from `/input/<id>.in` and writes exact shortest-path answers to `/output/<id>.out`. One Dijkstra run per distinct query source; when every edge weighs 0, 1 or 2 it switches to bucket Dial instead of a heap. Answers are exact integers (paths up to ~10^16, so no floats anywhere; infinity is 10^18).

Local checks: grade-local 100/100 on the 4 public examples, and correct on 10 generated cases that mirror the hidden tests (edge graphs, no edges, sparse 15k/30k, 20k-node chain with 10^11–10^12 weights, 15k-edge fan-out, 50k repeated queries, 0/1/2 ties, road grid, 291 sources, mixed graph). p1-practice runs in 98 ms on this machine; the house reference took 380 ms on the grader for the same case.

## Run it

```sh
python3.13 main.py
```

The grader mounts the case at `/input/<id>.in` and reads answers from `/output/<id>.out`. `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` override those paths when set. After writing the output, the program reads it back and fails loudly if the line count or any token is wrong.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
