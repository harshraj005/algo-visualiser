# Wireframes

## Sorting / Searching / Graph / Tree screen
```
+----------------------------------------------------------------+
|  Algorithm Visualiser                                          |
+------------------+---------------------------------------------+
| SIDEBAR          |  Bubble Sort            Time: O(n^2)        |
|                  |                         Space: O(1)         |
| Category         | +-----------------------------------------+ |
|  (o) Sorting     | |                                         | |
|  ( ) Searching   | |     |   ||    |    ||   |||   |         | |
|  ( ) Graphs      | |     bars coloured by state              | |
|  ( ) Trees       | |                                         | |
|  ( ) Scheduling  | +-----------------------------------------+ |
|                  |  Yellow = compare  Red = swap  Green = done |
| Algorithm        |                                             |
|  [Bubble Sort v] |  Step 12 / 45                               |
|                  |  'Compare 5 and 3: 5 > 3, so swap them.'    |
| Input            |                                             |
|  [5,3,8,1,9]     |  [<< Prev] [ Play/Pause ] [Next >>] [Reset] |
|  [Random] [Run]  |  Step:  |-----o-----------------|          |
|  Size: [10]      |  Speed: |------o----------------|          |
+------------------+---------------------------------------------+
```
For graphs and trees the bar chart area becomes a Graphviz drawing, and the
input box takes an edge list (A-B, A-C, B-D) plus a start node.

## Scheduling screen
```
+----------------------------------------------------------------+
|  Algorithm Visualiser                                          |
+------------------+---------------------------------------------+
| SIDEBAR          |  Round Robin                                |
|  Category:       |  Process table (editable)                   |
|   Scheduling     |   PID | Arrival | Burst | Priority          |
|                  |   P1  |    0    |   5   |    2              |
| Algorithm        |   P2  |    1    |   3   |    1              |
|  [Round Robin v] |   P3  |    2    |   4   |    3              |
|                  |   [+ Add process]                           |
| Quantum: [2]     |                                             |
|                  |  Gantt chart (grows as time advances)       |
| [Run]            |  | P1 | P2 | P3 | P1 | P2 | ...              |
|                  |  0    2    4    6    8                       |
|                  |  Time now: 6   Ready queue: [P2, P3]        |
|                  |  [<< Prev] [ Play/Pause ] [Next >>] [Reset] |
|                  |                                             |
|                  |  Result table: Completion | TAT | Waiting   |
|                  |  Average WT: 4.2     Average TAT: 8.1       |
+------------------+---------------------------------------------+
```
