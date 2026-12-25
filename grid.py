def make_grid():
    grid = {
        "rows": 10,
        "cols": 10,
        "start": (0, 0),
        "goal": (9, 9),
        "obstacles": [],
        "slow_zones": [],
        "free_cost": 1,
        "slow_cost": 3,
    }
    return grid

def is_inside(grid, row, col):
    return 0 <= row < grid["rows"] and 0 <= col < grid["cols"]

def is_obstacle(grid, row, col):
    return (row, col) in grid["obstacles"]

def get_cost(grid, row, col):

    if (row, col) in grid["slow_zones"]:
        return grid["slow_cost"]

    return grid["free_cost"]

def set_start(grid, row, col):

    if not is_inside(grid, row, col):
        return False

    if is_obstacle(grid, row, col):
        return False

    if (row, col) == grid["goal"]:
        return False
    grid["start"] = (row, col)
    return True

def set_goal(grid, row, col):

    if not is_inside(grid, row, col):
        return False

    if is_obstacle(grid, row, col):
        return False

    if (row, col) == grid["start"]:
        return False
    grid["goal"] = (row, col)
    return True

def get_neighbors(grid, row, col):
    neighbors = []

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in directions:
        nr = row + dr
        nc = col + dc

        if not is_inside(grid, nr, nc):
            continue

        if is_obstacle(grid, nr, nc):
            continue
        neighbors.append((nr, nc))
    return neighbors

def reset_grid(grid):
    grid["obstacles"] = []
    grid["slow_zones"] = []
    grid["start"] = (0, 0)
    grid["goal"] = (9, 9)
