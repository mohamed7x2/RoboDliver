import time
from grid import get_cost, get_neighbors

def heuristic(grid, row, col):
    gr = grid["goal"][0]
    gc = grid["goal"][1]
    return abs(row - gr) + abs(col - gc)

def astar_search(grid):
    start_time = time.time()
    start = grid["start"]
    goal = grid["goal"]
    h_start = heuristic(grid, start[0], start[1])

    queue = [(h_start, h_start, 0, start, [start])]
    visited = []
    explored = []
    expanded = 0

    while queue:

        lowest = 0
        for i in range(len(queue)):
            if queue[i][0] < queue[lowest][0]:
                lowest = i
            elif queue[i][0] == queue[lowest][0]:
                if queue[i][1] < queue[lowest][1]:
                    lowest = i
        _, _, g, node, path = queue.pop(lowest)

        if node in visited:
            continue
        visited.append(node)
        explored.append(node)
        expanded = expanded + 1

        if node == goal:
            return {
                "path": path,
                "cost": g,
                "expanded": expanded,
                "explored": explored,
                "time": time.time() - start_time,
            }

        for neighbor in get_neighbors(grid, node[0], node[1]):
            if neighbor in visited:
                continue
            new_g = g + get_cost(grid, neighbor[0], neighbor[1])
            new_h = heuristic(grid, neighbor[0], neighbor[1])
            new_f = new_g + new_h
            queue.append((new_f, new_h, new_g, neighbor, path + [neighbor]))

    return {
        "path": None,
        "cost": None,
        "expanded": expanded,
        "explored": explored,
        "time": time.time() - start_time,
    }

def ucs_search(grid):
    start_time = time.time()
    start = grid["start"]
    goal = grid["goal"]

    queue = [(0, start, [start])]
    visited = []
    explored = []
    expanded = 0

    while queue:

        lowest = 0
        for i in range(len(queue)):
            if queue[i][0] < queue[lowest][0]:
                lowest = i
        cost, node, path = queue.pop(lowest)

        if node in visited:
            continue
        visited.append(node)
        explored.append(node)
        expanded = expanded + 1

        if node == goal:
            return {
                "path": path,
                "cost": cost,
                "expanded": expanded,
                "explored": explored,
                "time": time.time() - start_time,
            }

        for neighbor in get_neighbors(grid, node[0], node[1]):
            if neighbor in visited:
                continue
            new_cost = cost + get_cost(grid, neighbor[0], neighbor[1])
            queue.append((new_cost, neighbor, path + [neighbor]))

    return {
        "path": None,
        "cost": None,
        "expanded": expanded,
        "explored": explored,
        "time": time.time() - start_time,
    }
