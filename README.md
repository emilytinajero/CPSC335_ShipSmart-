# ShipSmart

Algorithm-powered same-day delivery planner for a local fulfillment center.

ShipSmart helps a warehouse plan deliveries by using algorithms and data structures to search records, prioritize shipments, optimize loading decisions, generate delivery routes, scan delivery notes for important details, and analyze road networks for the most optimal routes. 

CPSC 335 Algorithm Engineering - Final Project (pairs). All data is simulated for learning.

## Quick start
```
pip install -r requirements.txt
streamlit run app.py          # the app opens in your browser
python check_project.py       # which parts of core.py pass
python main.py --demo         # every part, printed in the terminal
```
## Project Overview

This project demonstrates the practical application of algorithms covered throughout the semester in CPSC 335.

These algorithms include, but are not limited, to:

* Hash Tables
* Binary Search
* Priority Queues
* Merge Sort
* Greedy Algorithms
* Dynamic Programming
* Graph Algorithms
* The Traveling Salesperson Problem (TSP)
* Knuth-Morris-Pratt (KMP) String Matching

## Deployment

### Live Streamlit App

**https://shipsmart-tinajero-mohammadhashemi.streamlit.app/**

### Github Repository

**https://github.com/emilytinajero/CPSC335_ShipSmart-**

## Project Screenshot

![ShipSmart App Screenshot](images/ShipSmartApp_Image.png)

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
| 8 | tour_brute_force, tour_heuristic | Together (brute force: Student A, heuristic: Student B) | Done, passes self-check |

Current `python check_project.py` result: **8 of 8 parts pass**, rules check OK (no banned built-ins).

## Student A: data and text (Parts 1, 2, 3, 7)

All code is in `core.py`. Parts 1-3 provide the core data structures used throughout the project, while Part 7 powers the note and message scanning features.

### Part 1: `build_index(records, key)`, fast shipment lookup

- Builds a hash-table index that maps each key value to the first record seen with that value
- Tracks duplicate keys separaetly and returns them in the order found
- Uses Python dictionaries for average O(1) lookups
- Time: O(n)

### Part 2: `merge_sort(items, key)` and `lower_bound(sorted_items, target)`

- `merge_sort` recursivley splits the list `items` into smaller halves, sorts them, and merges them back together
- The implementation is stable: records with equal keys keep their original order
- `lower_bound` performs binary search and returns the first index whos key value is greater than or equal to `target`.
- Time:
    - `merge_sort` : O(n log n)
    - `lower_bound` : O(log n)

### Part 3: `MinHeap` priority queue

- Implements a custom binary min-heap without using Python's `heapq` module
- Stores entries as `(priority, insertion_counter, item)`.
- The insertion coutner preserves FIFO behavior when priorities are tied
- `push` uses a bubble-up operation
- `pop` uses a bubble-down operation
- `peek` returns the minimum element without removing it
- Time:
    - `push` : O(log n)
    - `pop` : O(log n)
    - `peek` : O(1)

### Part 7: `kmp_search(text, pattern)`, note and message scanning

- Uses the Knuth-Morris-Pratt (KMP) string matching algorithm to efficiently search delivery notes and warehouse messages
- Builds a failure table (`failure_table`) that stores the longest prefix-suffix information for each position in the pattern
- Scanes the text without moving backwards and supports overlapping matches
- Time : O(n + m)

### How Parts 1-3 and 7 were tested

- `python check_project.py` : Parts 1, 2, 3, and 7 pass.
- Additional testing included (not in repo):
    - Empty lists and single-element lists
    - Stable sorting behavior examples
    - KMP overlapping matches
- The corresponding Streamlit tabs run successfully without errors.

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

## Part 8: Route Optimization

### `tour_brute_force(start, stops, dist)`

- tries every possible ordering of the stops using `itertools.permutations`.
- Calculates total route cost for each possible tour
- Returns the most optimal route and its cost
- Time : `O(n!)`

### `tour_heuristic(start, stops, dist)`

- Step 1, nearest neighbor: starting at the warehouse, always go to the closest stop not visited yet. This builds a full route quickly.
- Step 2, 2-opt: try reversing every segment of the route (the warehouse always stays first). Keep any reversal that makes the route shorter, and repeat until no reversal helps.
- Produces a good route much faster than brute force, but not always the best one. On the app's 7 default stops it found the exact best route (94 min); in one 6-stop example it was 12 min (11.5%) longer than the exact answer.
- Time : `O(n^2)` for nearest neighbor, then `O(n^3)` per 2-opt pass (`O(n^2)` reversals, each checked in `O(n)`). All 17 zones take under a millisecond.

### How Part 8 was tested

- `python check_project.py`: Part 8 passes
- Comapred brute-force and heuristic routes on the provided warehouse map
- Verified brute-force solution always produced the minimum route cost
- Verified heuristic solution produced valid routes with smaller time complexity
- Tested by both **Emily Tinajero** and **Mohammadhossein Mohammadhashemi**