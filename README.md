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