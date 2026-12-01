"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """
    index = {} #maps key values to first record seen

    duplicates = [] # stores duplicate keys

    for r in records:
        temp_key = r[key] # gets value used for indexing
        if temp_key in index:
                duplicates.append(temp_key)  # tracks duplicate keys
        else:
            index[temp_key] = r 

    return (index, duplicates)
    


# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """
    if len(items) <= 1:
        return items  # base case

    middle = len(items) // 2

    # recursively sorts through each half of items
    left_sort = merge_sort(items[:middle], key)
    right_sort = merge_sort(items[middle:], key)

    merged = []

    left_index = 0
    right_index = 0

    # merges two sorted halves
    while left_index < len(left_sort) and right_index < len(right_sort):
        if key(left_sort[left_index]) <= key(right_sort[right_index]): # on ties take from left to keep stable
            merged.append(left_sort[left_index])
            left_index += 1
        else:
            merged.append(right_sort[right_index])
            right_index += 1

    # appends remaining items from left half
    while left_index < len(left_sort):
        merged.append(left_sort[left_index])
        left_index += 1

    # appends remaining items from right half
    while right_index < len(right_sort):
        merged.append(right_sort[right_index])
        right_index += 1
    
    return merged





def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    lo = 0

    hi = len(sorted_items) - 1

    result = len(sorted_items)

    # binary serach
    while lo <= hi:
        middle = (lo + hi) // 2

        middle_item = sorted_items[middle]

        # searches the right half
        if key(middle_item) < target:
            lo = middle + 1
        else:
            # stores possible answer + keeps searching left
            result = middle
            hi = middle - 1
  
    return result
        
        


# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""
        entry = (priority, self._count, item) # stores entries

        self._a.append(entry)

        self._count += 1

        i = len(self._a) - 1 # starts at new node

        # bubble up until order restored
        while i > 0:
            parent = (i-1) // 2

            # move smaller priroity towards root
            if self._a[i] < self._a[parent]:

                self._a[i], self._a[parent] = self._a[parent], self._a[i]
                i = parent
            else:
                break

    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""

        # base case
        if len(self._a) == 0:
            raise IndexError("Heap is empty")

        entry = self._a[0]
        smallest_priority = (entry[0], entry[2]) # stores smallest priority without removing it

        return smallest_priority



    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""

        if len(self._a) == 0:
            raise IndexError("Heap is empty")

        root_entry = self._a[0]

        if len(self._a) == 1:
            self._a.pop() # removes only element in the heap
            return (root_entry[0], root_entry[2])

        # moves last element to roto
        self._a[0] = self._a[-1]
        self._a.pop()

        i = 0

        # bubble down until order is restored
        while True:

            smallest_priority = i # assumes current node is the smallest

            left_child = 2*i + 1
            right_child = 2*i + 2

            # checks if left child is smaller
            if left_child <len(self._a):
                if self._a[left_child] < self._a[smallest_priority]:
                    smallest_priority = left_child

            # checks if right child is smaller
            if right_child < len(self._a):
                if self._a[right_child] < self._a[smallest_priority]:
                    smallest_priority = right_child

            if smallest_priority == i:
                break

            # swaps the smaller child and continues
            self._a[i], self._a[smallest_priority] = self._a[smallest_priority], self._a[i]
            i = smallest_priority

        return (root_entry[0], root_entry[2])



# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_ids, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """
    # merge_sort is smallest first, so sort by the NEGATIVE ratio to get the
    # highest value per kg first. merge_sort is stable, so equal ratios keep
    # their original order.
    ordered = merge_sort(items, key=lambda it: -(it["value"] / it["weight"]))

    chosen_ids = []
    total_value = 0
    total_weight = 0

    # walk the ordered items and take every one that still fits
    for it in ordered:
        if total_weight + it["weight"] <= capacity:
            chosen_ids.append(it["id"])
            total_value += it["value"]
            total_weight += it["weight"]

    return (chosen_ids, total_value, total_weight)


# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    n = len(items)

    if n == 0 or capacity <= 0:  # base case: nothing to take or no room
        return ([], 0, 0)

    # best[i][c] = best value using the first i items with capacity c
    # row 0 (no items) is all zeros
    best = [[0] * (capacity + 1) for _ in range(n + 1)]

    # fill the table one item (row) at a time
    for i in range(1, n + 1):
        w = items[i - 1]["weight"]
        v = items[i - 1]["value"]
        prev_row = best[i - 1]
        row = best[i]
        for c in range(capacity + 1):
            row[c] = prev_row[c]  # option 1: skip item i
            if w <= c and prev_row[c - w] + v > row[c]:
                row[c] = prev_row[c - w] + v  # option 2: take item i

    # walk back from best[n][capacity]: if the value changed between row i-1
    # and row i, item i must have been taken
    chosen = []
    c = capacity
    for i in range(n, 0, -1):
        if best[i][c] != best[i - 1][c]:
            chosen.append(items[i - 1])
            c -= items[i - 1]["weight"]

    chosen.reverse()  # walked back from the end, so flip to match the items order

    chosen_ids = []
    total_value = 0
    total_weight = 0
    for it in chosen:
        chosen_ids.append(it["id"])
        total_value += it["value"]
        total_weight += it["weight"]

    return (chosen_ids, total_value, total_weight)


# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    # the blocked edge may not be used in either direction
    blocked = set()
    if blocked_edge is not None:
        u, v = blocked_edge
        blocked = {(u, v), (v, u)}

    hops = {start: 0}  # also works as the visited set

    queue = deque([start])

    while queue:
        node = queue.popleft()  # FIFO: closest nodes come out first

        for neighbor, _ in graph.get(node, []):
            if (node, neighbor) in blocked:
                continue  # closed road, can't use it

            # first time we see a node is through the fewest hops
            if neighbor not in hops:
                hops[neighbor] = hops[node] + 1
                queue.append(neighbor)

    return hops


def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    dist = {start: 0}
    prev = {start: None}
    done = set()  # nodes whose shortest distance is final

    heap = MinHeap()
    heap.push(0, start)

    while len(heap) > 0:
        d, node = heap.pop()  # closest node not finished yet

        # skip old heap entries for a node we already finished
        if node in done:
            continue
        done.add(node)

        # relax every edge out of this node
        for neighbor, weight in graph.get(node, []):
            new_dist = d + weight
            if neighbor not in dist or new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                prev[neighbor] = node
                heap.push(new_dist, neighbor)

    return (dist, prev)


def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """
    # union-find: every node starts as its own component
    parent = {}
    rank = {}
    for node in nodes:
        parent[node] = node
        rank[node] = 0

    def find(x):
        # an edge may name a node missing from nodes, so add it on the fly
        if x not in parent:
            parent[x] = x
            rank[x] = 0
        # walk up to the root of x's component
        root = x
        while parent[root] != root:
            root = parent[root]
        # path compression: point every node on the way straight at the root
        while parent[x] != root:
            next_node = parent[x]
            parent[x] = root
            x = next_node
        return root

    def union(a, b):
        # union by rank: hang the shorter tree under the taller one
        if rank[a] < rank[b]:
            a, b = b, a
        parent[b] = a
        if rank[a] == rank[b]:
            rank[a] += 1

    # cheapest edges first (stable, so equal costs keep their input order)
    ordered = merge_sort(edges, key=lambda e: e[2])

    tree_edges = []
    total_cost = 0

    for u, v, cost in ordered:
        root_u = find(u)
        root_v = find(v)
        # only add the edge if it joins two different components (no cycle)
        if root_u != root_v:
            union(root_u, root_v)
            tree_edges.append((u, v, cost))
            total_cost += cost

    return (tree_edges, total_cost)


# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    n = len(text)
    m = len(pattern)

    if m == 0: # base case
        return []

    failure_table = [0 for _ in range(m)]

    k = 0

    # builds the failure table 
    for i in range(1,m):
        while k > 0 and pattern[i] != pattern[k]:
            k = failure_table[k-1] # goes back to previous prefix

        if pattern[i] == pattern[k]:
            k += 1 # extends prefix match

        failure_table[i] = k # stores the longest prefix-suffix length

    matches = []

    j = 0

    # scans text using the previously made failure table
    for i in range(0, n):
        while j > 0 and text[i] != pattern[j]:
            j = failure_table[j-1]

        if text[i] == pattern[j]:
            j += 1

        if j == m:
            matches.append(i - m + 1) # found complete match
            j = failure_table[j - 1] # allows for overlapping matches

    return matches

    
        

# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    # base case
    if len(stops) == 0:
        return ([start], 0)

    best_order = None
    best_cost = float("inf") # tracks the cheapest order found

    # trys every possible order of the stops
    for p in permutations(stops):

        order = [start] + list(p) # builds complete tour beginning at start
        cost = tour_cost(order, dist) # calculates total cost

        # updates best order if lower cost is found
        if cost < best_cost:
            best_cost = cost
            best_order = order

    return (best_order, best_cost)

    


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    # base case: no stops to visit
    if len(stops) == 0:
        return ([start], 0)

    # step 1: nearest neighbor
    order = [start]
    visited = set()
    current = start

    while len(order) < len(stops) + 1:
        closest = None
        for s in stops:
            # strict < keeps the first closest stop when there is a tie
            if s not in visited and (closest is None or dist[current][s] < dist[current][closest]):
                closest = s
        order.append(closest)
        visited.add(closest)
        current = closest

    best_cost = tour_cost(order, dist)

    # step 2: 2-opt, reverse a segment whenever that makes the tour shorter
    n = len(order)
    improved = True

    while improved:
        improved = False
        # i starts at 1 so the start place always stays first
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                # reverse the stops from position i to j
                new_order = order[:i] + order[i:j + 1][::-1] + order[j + 1:]
                new_cost = tour_cost(new_order, dist)
                if new_cost < best_cost:
                    order = new_order  # keep the shorter tour
                    best_cost = new_cost
                    improved = True  # something changed, so check again

    return (order, best_cost)


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best
