from grid import make_grid, set_start, set_goal
from algorithms import astar_search, ucs_search

def test_empty_map():
    grid = make_grid()
    result_a = astar_search(grid)
    result_u = ucs_search(grid)
    assert result_a["path"] is not None
    assert result_u["path"] is not None
    assert result_a["cost"] == 18
    assert result_u["cost"] == 18

    assert len(result_a["path"]) - 1 == 18
    assert len(result_u["path"]) - 1 == 18
    assert result_a["expanded"] == 19
    assert result_u["expanded"] == 100
    print("  A* cost 18, expanded 19 - UCS cost 18, expanded 100")

def test_obstacle_detour():
    grid = make_grid()

    for row in range(8):
        grid["obstacles"].append((row, 5))
    result_a = astar_search(grid)
    result_u = ucs_search(grid)
    assert result_a["path"] is not None
    assert result_u["path"] is not None
    assert result_a["cost"] == 18
    assert result_u["cost"] == 18

    for cell in result_a["path"]:
        assert cell not in grid["obstacles"]
    for cell in result_u["path"]:
        assert cell not in grid["obstacles"]
    assert result_a["expanded"] == 19
    assert result_u["expanded"] == 66
    print("  A* cost 18, expanded 19 - UCS cost 18, expanded 66")

def test_slow_zone():
    grid = make_grid()
    assert set_goal(grid, 0, 4) is True

    grid["slow_zones"].append((0, 1))
    grid["slow_zones"].append((0, 2))
    grid["slow_zones"].append((0, 3))

    result_a = astar_search(grid)
    result_u = ucs_search(grid)
    assert result_a["cost"] == 6
    assert result_u["cost"] == 6
    assert len(result_a["path"]) - 1 == 6
    assert len(result_u["path"]) - 1 == 6
    assert result_a["expanded"] == 8
    assert result_u["expanded"] == 24
    print("  Direct slow route cost 10 - chosen route cost 6")

def test_no_path_and_invalid():
    grid = make_grid()

    for col in range(10):
        grid["obstacles"].append((5, col))
    result_a = astar_search(grid)
    result_u = ucs_search(grid)
    assert result_a["path"] is None
    assert result_a["cost"] is None
    assert result_u["path"] is None
    assert result_u["cost"] is None
    assert result_a["expanded"] == 50
    assert result_u["expanded"] == 50

    grid2 = make_grid()
    grid2["obstacles"].append((3, 3))
    assert set_start(grid2, 3, 3) is False
    assert set_start(grid2, -1, 0) is False
    assert set_start(grid2, 10, 5) is False
    assert set_start(grid2, 9, 9) is False
    print("  Full wall: NO SOLUTION - invalid starts rejected")

def run_one(name, test_function):
    print(name)
    try:
        test_function()
    except Exception:
        print("  " + name + ": FAIL")
        return False
    print("  " + name + ": PASS")
    return True

def main():
    passed = 0
    if run_one("Test 1 - Empty map", test_empty_map):
        passed = passed + 1
    if run_one("Test 2 - Obstacle detour", test_obstacle_detour):
        passed = passed + 1
    if run_one("Test 3 - Slow zone", test_slow_zone):
        passed = passed + 1
    if run_one("Test 4 - No path and invalid inputs",
               test_no_path_and_invalid):
        passed = passed + 1
    print("Passed " + str(passed) + " of 4 tests")

if __name__ == "__main__":
    main()
