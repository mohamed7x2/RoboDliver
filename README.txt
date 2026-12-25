RoboDliver - Phase 2
Team Name: The Wolves

HOW TO RUN
Open this folder (robodliver) in Visual Studio Code.
Open a terminal in this folder and run:
python main.py

HOW TO RUN THE TESTS
In the same folder, run:
python tests.py
It runs 4 simple tests and prints PASS or FAIL for each one.
TEST_RESULTS.txt has a short record of the 4 tests:
what was tested, expected result, and actual result.

FILES
main.py          - Starts the project. Run this file.
grid.py          - Map functions. The grid is a dictionary.
algorithms.py    - Search functions: astar_search, ucs_search.
ui.py            - Simple Tkinter window (run_ui function).
tests.py         - Simple tests. Run with: python tests.py
TEST_RESULTS.txt - Short record of the test results.
PROGRESS_UPDATE.txt - Brief Phase 2 progress update.
README.txt       - This file.

MAIN FUNCTIONS
make_grid()      - Makes the 10x10 map dictionary.
                   Free cost 1, slow zone cost 3, obstacle blocked.
                   Movement is 4 directions only, no diagonal.
astar_search()   - A* search. f(n) = g(n) + h(n).
                   h = Manhattan distance.
ucs_search()     - Uniform Cost Search. Uses g(n) only.
run_ui()         - Tkinter window. Draws the map, shows results.
The code uses plain functions, lists and dictionaries,
like in the course labs. No classes.

USE
Click Start / Goal / Obstacle / Slow Zone / Erase,
then click cells on the map.
Press Run A*, Run UCS, or Compare Both.
Clear Path removes the path, Reset Map clears the map.
Results show path length too. Path length in steps is
the number of cells in the path minus 1.
On an empty map the cost is 18 and the length is 18.
Compare Both shows two result lines, one for A* and one
for UCS: Found, Cost, Length, Expanded, and Time.
Explored cells: after a run, the cells the algorithm
expanded are drawn in light blue. The final path is blue,
start is green, goal is red, obstacle is black,
slow zone is orange. Clear Path, Reset Map, or clicking
to change the map clears the explored cells.
If there is no path, the program shows: NO SOLUTION
