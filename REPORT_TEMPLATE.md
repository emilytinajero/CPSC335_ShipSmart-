# CPSC 335 Final Project Report

Export this file as a PDF named `Report_<Theme>_<LastName1>_<LastName2>.pdf` and submit it on Canvas.

## 1. Team and project
- Project option: **ShipSmart**
- Student A (Parts 1, 2, 3, 7): **Emily Tinajero**
- Student B (Parts 4, 5, 6):
- Why we chose this project (2-3 sentences): **We chose ShipSmart as our project because it applies algorithms to a realistic logisitcs problem that many companies face every day. This project allowed us to explore how data strcutures and optimization techniques work together to improve real-world operations.**

## 2. Links
- Live app (Streamlit Community Cloud): https://
- GitHub repository: **https://github.com/emilytinajero/CPSC335_ShipSmart-/tree/main**

## 3. Self-check result
Paste a screenshot of `python check_project.py` (the summary lines).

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
| 8 | tour_heuristic | | |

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
Using your app, describe one setting where greedy loses to DP. Give the numbers from both, and explain in your own words why greedy's choice was worse.

## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds on your laptop?
- In one example, how far was the heuristic from the exact answer?
- In 2-3 sentences: why can't we use brute force for 50 stops?

## 8. Limitations

- **Simulated Data**
    - This applications uses a fixed, simluated dataset rather than real delivery data. As a result, the results may not reflect accurate real-world scenarios. 

- **Route Optimization Scalability**
    - Because the `tour_brute_force` route optimizer has a runtime of O(n!), it is impractival to use for larger route-planning problems. The heurisitc solution would be required instead in order to avoid any issues. 

## 9. Contributions

- **Emily Tinajero: Student A Contributions**
    - For this project I built `build_index`, `merge_sort`, `lower_bound`, `MinHeap.push/pop`, and the `kmp_search` functions. I also implemented the `tour_brute_force` function in Part 8 along with the doubling test, Big-O table, and limitations sections of the report_template.md. I thourougly tested Parts 1-3, and 7 to ensure they passed all tests and did not use any built-ins that were not allowed. 
