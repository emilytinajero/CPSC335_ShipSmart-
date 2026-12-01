# CPSC 335 Final Project Report

Export this file as a PDF named `Report_<Theme>_<LastName1>_<LastName2>.pdf` and submit it on Canvas.

## 1. Team and project
- Project option: **ShipSmart**
- Student A (Parts 1, 2, 3, 7): **Emily Tinajero**
- Student B (Parts 4, 5, 6): **Mohammadhossein Mohammadhashemi**
- Why we chose this project (2-3 sentences): **We chose ShipSmart as our project because it applies algorithms to a realistic logisitcs problem that many companies face every day. This project allowed us to explore how data strcutures and optimization techniques work together to improve real-world operations.**

## 2. Links
- Live app (Streamlit Community Cloud): **https://shipsmart-tinajero-mohammadhashemi.streamlit.app/**
- GitHub repository: **https://github.com/emilytinajero/CPSC335_ShipSmart-/tree/main**

## 3. Self-check result

**Screenshot of our `python check_project.py` summary**

![Summary Screenshot](images/summary_image.png)

## 4. Big-O table
| Part | Function | Time complexity | One sentence: why |
|---|---|---|---|
| 1 | build_index | O(n) | Processes each record one and uses average O(1) dictionary lookups. |
| 2 | merge_sort | O(n log n) | The list is repeatedly divided in half and merged back together |
| 2 | lower_bound | O(log n) | Binary search halves the remaining search range with each step |
| 3 | MinHeap.push / pop | O(log n) | Bubble-up and bubble-down operations move through the height of the heap |
| 4 | greedy_select | O(n log n) | Dominated by sorting items before making a single linear pass. |
| 5 | dp_select | O(n x capacity) | Fills a table of size itmes x capacity once. |
| 6 | bfs_reachable | O(V + E) | Each vertex and edge is explored at **most** once. |
| 6 | dijkstra | O((V + E) log V) | Uses a MinHeap to process vertices and edges efficiently. |
| 6 | mst_kruskal | O(E log E) | Edges are sorted once before union-find operations are performed. |
| 7 | kmp_search | O(n + m) | Builds a failure table and scans the text without moving backwards |
| 8 | tour_brute_force | O(n!) | Evaluates every possible ordering of the stops. |
| 8 | tour_heuristic | O(n^2) + O(n^3) per 2-opt pass | Nearest neighbor checks every unvisited stop at each step, then each 2-opt pass tries O(n^2) segment reversals and costs each new route in O(n), repeating until no reversal helps. |

## 5. Doubling test (Speed report tab)

### `merge_sort`

![merge_sort doubling test](images/merge_sort_image.png)

- When n doubles, the running time increases by approximately 2.1-2.4x.

- This closely matches the expected `O(n log n )` time complexity. Since `merge_sort` performs a recursive divide-and-conquer process, then merges all elements during each level of recursion, the running time grows slightly more than linear but significantly less than quadratic.

### `dp_select`

![dp_select doubling test](images/dp_select_image.png)

- When n doubles, the running time increases by approximately 2x. There is one outlier of 2.8x, but the overall trend remains close to doubling.

- This doubling test matches the expected O(n x capacity) complexity because the DP table grows proportionally with the number of items and the capacity. 

## 6. Greedy vs dynamic programming

**Setting:** the "4–5 · Greedy vs DP" tab with its default settings: express van weight limit **48 kg** and the top **15** orders from the packing queue.

| Method | Delivery value | Weight used |
|---|---|---|
| Greedy (`greedy_select`) | **238** | 42 of 48 kg |
| Dynamic programming (`dp_select`) | **273** | 48 of 48 kg |

DP finds **35 more** delivery value than greedy.

- Both methods start with the same four orders, the ones with the best value per kg: SS-618012, SS-921057, SS-648395 and SS-570299. Together they weigh 22 kg and are worth 184, which leaves 26 kg of room.

- Greedy's next pick is SS-474604 (14 kg, value 49, 3.50 per kg) instead of SS-458902 (26 kg, value 89, 3.42 per kg), because its ratio is slightly higher. That leaves only 12 kg, and every remaining order but one is too heavy for it. Greedy can only add SS-379187 (6 kg, value 5) and finishes at 238 with 6 kg of the van unused.

- DP takes SS-458902 instead. It fills the remaining 26 kg exactly and is worth 89 by itself, more than the 49 + 5 = 54 that greedy got out of the same space.

- Greedy's choice was worse because it picks one order at a time by ratio and never goes back. A slightly better ratio on a medium order used up the space where a large, valuable order would have fit. DP works out the best value for every capacity from 0 to 48 kg, so it compares whole combinations instead of single orders.

- This is not a rare case: with the same 15 orders, greedy loses to DP at 53 of the 131 van limits the slider allows (20–150 kg).

## 7. The NP-hard part

**Up to how many stops does brute force finish in under 5 seconds on your laptop?**

**10 stops** (2.65 s). With 11 stops it took 32.4 s. We timed `tour_brute_force` on the ShipSmart road map, adding the most urgent stops first (the same order the app uses for its default stops):

| Stops | Orders tried (n!) | Brute force time |
|---|---|---|
| 7 | 5,040 | 0.004 s |
| 8 | 40,320 | 0.03 s |
| 9 | 362,880 | 0.26 s |
| 10 | 3,628,800 | 2.65 s |
| 11 | 39,916,800 | 32.4 s |

Each extra stop multiplies the number of orders by the new stop count, and the times follow that: about 10x from 9 to 10 stops and about 12x from 10 to 11.

**In one example, how far was the heuristic from the exact answer?**

With the app's 7 default stops, the heuristic found the exact best route (94 min for both). To see it miss, select these 6 stops in the Part 8 tab: Harbor Plaza, Hillcrest, Pioneer Apartments, Old Town, Eastside Market, Maple Court.

- Brute force (exact): **104 min**
- Heuristic (nearest neighbor + 2-opt): **116 min**
- The heuristic route is **12 min (11.5%) longer** than the best route.

Most of the time it is much closer: over 200 random sets of 7 stops, the heuristic found the exact best route 187 times and was 0.6% longer on average (12.8% in the worst case).

**In 2-3 sentences: why can't we use brute force for 50 stops?**

Brute force tries every order of the stops, and 50 stops have 50! ≈ 3.0 × 10^64 orders. At the speed we measured (about 1.4 million orders per second), that would take about 7 × 10^50 years, far longer than the age of the universe (about 1.4 × 10^10 years). Each added stop multiplies the work instead of adding to it, so a faster computer would not help, and a heuristic like nearest neighbor + 2-opt is needed: it planned a route through all 17 ShipSmart zones in under a millisecond.

## 8. Limitations

- **Simulated Data**
    - This applications uses a fixed, simluated dataset rather than real delivery data. As a result, the results may not reflect accurate real-world scenarios. 

- **Route Optimization Scalability**
    - Because the `tour_brute_force` route optimizer has a runtime of O(n!), it is impractival to use for larger route-planning problems. The heurisitc solution would be required instead in order to avoid any issues. 

## 9. Contributions

- **Emily Tinajero: Student A Contributions**
    - For this project I built `build_index`, `merge_sort`, `lower_bound`, `MinHeap.push/pop`, and the `kmp_search` functions. I also implemented the `tour_brute_force` function in Part 8 along with the doubling test, Big-O table, and limitations sections of the report_template.md. I thourougly tested Parts 1-3, and 7 to ensure they passed all tests and did not use any built-ins that were not allowed. 

- **Mohammadhossein Mohammadhashemi: Student B Contributions**
    - For this project I built `greedy_select`, `dp_select`, `bfs_reachable`, `dijkstra`, and `mst_kruskal` for Parts 4-6, and the `tour_heuristic` function in Part 8. I also wrote the greedy vs dynamic programming and NP-hard sections of the report. I tested Parts 4-6 and 8 with `check_project.py` and with extra random tests that compared each answer to a brute-force or reference result, and checked that the matching app tabs run without errors.
