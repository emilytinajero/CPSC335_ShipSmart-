# ShipSmart

Algorithm-powered same-day delivery planner for a local fulfillment center.

ShipSmart helps a warehouse plan deliveries by using algoirthms and data strcuturs to search records, prioritize shipments, optimize loading decisions, generate delivery routes, scan delivery notes for important details, and analyze road networks for the most optimal routes. 

CPSC 335 Algorithm Engineering - Final Project (pairs). All data is simulated for learning.

## Quick start
```
pip install -r requirements.txt
streamlit run app.py          # the app opens in your browser
python check_project.py       # which parts of core.py pass
python main.py --demo         # every part, printed in the terminal
```
## Project Overview

This project demonstrates our learned skills of the application of algorithms covered over the course of our semester in CPSC 335.

These algorithms include, but are not limited, to:

* Hash Tables
* Binary Search
* Prirority Queues
* Merge Sort
* Greedy Algorithms
* Dynamic Programming
* Graph Algorithms
* The Traveling Salesperson Problem (TSP)
* Knuth-Morris-Pratt (KMP) String Matching

## Features

### Part 1 - Record Lookup
 - Fast shipment lookup using hash-table indexing
 - Duplicate record detection

## Progress

| Part | Function(s) | Owner | Status |
|---|---|---|---|
| 1 | build_index | Student A | Done, passes self-check |
| 2 | merge_sort, lower_bound | Student A | Done, passes self-check |
| 3 | MinHeap | Student A | Done, passes self-check |
| 4 | greedy_select | Student B | Done, passes self-check |
| 5 | dp_select | Student B | Done, passes self-check |
| 6 | bfs_reachable, dijkstra, mst_kruskal | Student B | Done, passes self-check |
| 7 | kmp_search | Student A | Done, passes self-check |
| 8 | tour_brute_force, tour_heuristic | Together | tour_brute_force done; tour_heuristic still to do |

Current `python check_project.py` result: **7 of 8 parts pass**, rules check OK (no banned built-ins).

## Student B: decisions and routes (Parts 4, 5, 6)

All code is in `core.py`. Parts 4-6 reuse Student A's `merge_sort` (Part 2) and `MinHeap` (Part 3)
instead of Python's `sorted()` or `heapq`, as the rules require.

### Part 4: `greedy_select(items, capacity)`, the greedy van load
- Sorts the orders by delivery value per kg, highest first. It calls `merge_sort` with the key
  `-(value / weight)`: `merge_sort` puts the smallest first, so a negative key gives highest-ratio
  first. `merge_sort` is stable, so orders with equal ratios keep their original order.
- Walks that list once and takes every order that still fits in the van's weight limit.
- **Time: O(n log n)** for the sort, plus O(n) for the walk.
- It is fast but not always optimal. With the default 48 kg van and the 15 most urgent orders,
  greedy reaches a delivery value of **238**.

### Part 5: `dp_select(items, capacity)`, the optimal van load (0/1 knapsack)
- Builds a table `best[i][c]` = the best value using only the first `i` orders with `c` kg of room.
  Each cell takes the larger of *skip order i* (`best[i-1][c]`) and *take order i*
  (`best[i-1][c - w] + v`, only if it fits).
- Walks back from `best[n][capacity]`. If a cell differs from the one above it, that order was taken.
  The chosen ids come back in the same order as the input list.
- **Time: O(n × capacity)**, **space: O(n × capacity)**. This is pseudo-polynomial: doubling the
  capacity roughly doubles the running time.
- Always optimal. Same default setting: **273**, which is **35 more than greedy**.

### Part 6: graph algorithms on the road map
Graph format: `node -> [(neighbor, weight), ...]`, undirected.

- **`bfs_reachable(graph, start, blocked_edge=None)`**: breadth-first search with a
  `collections.deque`. It returns `{node: hops from start}`. The blocked edge is skipped in both
  directions, which models a closed road. The app uses this to show which zones are cut off when one
  link of the network breaks. **Time: O(V + E).**
- **`dijkstra(graph, start)`**: shortest drive times from the warehouse, using our own `MinHeap`.
  A node is final the first time it is popped, and any later, older heap entries for it are skipped.
  It returns `(dist, prev)`, and `path_to(prev, target)` rebuilds the route.
  **Time: O((V + E) log V).**
- **`mst_kruskal(nodes, edges)`**: the cheapest set of links that connects every zone. It sorts the
  edges by cost with `merge_sort`, then adds each edge whose two ends are in different components.
  Components are tracked with **union-find** (path compression and union by rank), which makes each
  check almost O(1). On a disconnected graph it returns a spanning forest.
  **Time: O(E log E)**, dominated by the sort.

### How Parts 4-6 were tested
- `python check_project.py`: Parts 4, 5 and 6 pass.
- Extra random tests (not in the repo) compared the results with reference answers:
  - greedy against the same rule written with Python's `sorted()`
  - DP against trying every subset (up to 11 items, including decimal values)
  - Dijkstra and BFS (with random blocked edges) against Bellman-Ford
  - Kruskal against trying every edge subset on small graphs

  Every case matched.
- The Streamlit tabs "4–5 · Greedy vs DP" and "6 · Routes & network" (all three modes: Dijkstra,
  MST and BFS failure check) run without errors.
