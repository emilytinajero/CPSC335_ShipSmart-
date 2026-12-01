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
Run the doubling test for TWO functions. For each, paste the table (or a screenshot) and answer:
- What ratio do you see when n doubles?
- Does it match your Big-O? If not, why might that be?

## 6. Greedy vs dynamic programming
Using your app, describe one setting where greedy loses to DP. Give the numbers from both, and explain in your own words why greedy's choice was worse.

## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds on your laptop?
- In one example, how far was the heuristic from the exact answer?
- In 2-3 sentences: why can't we use brute force for 50 stops?

## 8. Limitations
Two limitations of your app or of the simulated data.

## 9. Contributions
Each student writes 2-3 sentences on what they built and tested.
