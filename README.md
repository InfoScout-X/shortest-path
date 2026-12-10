[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/InfoScout-X/shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/InfoScout-X/shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins

- 比赛：Shortest Path Blitz: Fastest Solver Wins
- slug：`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
- 奖金：$2（第 1 名 $1.3 / 第 2 名 $0.4 / 第 3 名 $0.3）
- 截止：2026-12-13 07:00（北京时间）
- 入口：`main.py`（Python 3.13，标准库）

## 解法思路

读 `/input/<id>.in`（N M Q、M 条有向边 `u v w`、Q 个查询 `s t`），写 `/output/<id>.out`。

- 按查询源点分组，每个不同源点只跑一次 Dijkstra（二叉堆 `heapq`，精确整数距离，支持 0 权边、平行边、自环）。
- 每个源点的搜索在该源点的全部目标都被确定后立即停止，不搜全图。
- 重复查询共享结果；`s == t` 直接答 0；不可达答 -1。
- 输入用 `map(int, read().split())` 一次性解析。

## 本地测试

kit 全部 4 个公开用例输出与参考答案一致（p1-practice 136ms，cap 1600ms）；
另做 30 组随机图与朴素 Dijkstra 逐项对照，全部一致。详见 RESULTS.md。
