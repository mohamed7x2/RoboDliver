import tkinter as tk
from grid import is_inside, is_obstacle, set_start, set_goal, reset_grid
from algorithms import astar_search, ucs_search

CELL = 40

def run_ui(grid):

    state = {"mode": "obstacle", "path": [], "explored": []}

    window = tk.Tk()
    window.title("RoboDliver - Team The Wolves")
    canvas = tk.Canvas(window, width=400, height=400, bg="white")
    canvas.pack()
    label = tk.Label(window, text="Click cells, then run A* or UCS.",
                     justify="left", font=("Arial", 10))

    def cell_color(row, col):
        if (row, col) in grid["obstacles"]:
            color = "black"
        elif (row, col) in grid["slow_zones"]:
            color = "orange"
        elif (row, col) in state["explored"]:
            color = "lightblue"
        else:
            color = "white"
        if (row, col) in state["path"]:
            color = "blue"
        if (row, col) == grid["start"]:
            color = "green"
        if (row, col) == grid["goal"]:
            color = "red"
        return color

    def draw_grid():
        canvas.delete("all")
        for row in range(grid["rows"]):
            for col in range(grid["cols"]):
                x1, y1 = col * CELL, row * CELL
                canvas.create_rectangle(
                    x1, y1, x1 + CELL, y1 + CELL,
                    fill=cell_color(row, col), outline="black",)
                if (row, col) == grid["start"]:
                    canvas.create_text(x1 + 20, y1 + 20,
                                       text="S", fill="white")
                if (row, col) == grid["goal"]:
                    canvas.create_text(x1 + 20, y1 + 20,
                                       text="G", fill="white",font=("Arial", 12, "bold"))

    def on_click(event):
        row, col = event.y // CELL, event.x // CELL
        if not is_inside(grid, row, col):
            return
        mode = state["mode"]
        cell = (row, col)
        if mode == "start":
            if not set_start(grid, row, col):
                label.config(text="Start cannot be on obstacle or goal.")
                return
        elif mode == "goal":
            if not set_goal(grid, row, col):
                label.config(text="Goal cannot be on obstacle or start.")
                return
        elif mode == "obstacle":
            if cell == grid["start"] or cell == grid["goal"]:
                return
            if cell not in grid["obstacles"]:
                grid["obstacles"].append(cell)
            if cell in grid["slow_zones"]:
                grid["slow_zones"].remove(cell)
        elif mode == "slow":
            if cell == grid["start"] or cell == grid["goal"]:
                return
            if is_obstacle(grid, row, col):
                return
            if cell not in grid["slow_zones"]:
                grid["slow_zones"].append(cell)
        elif mode == "erase":
            if cell in grid["obstacles"]:
                grid["obstacles"].remove(cell)
            if cell in grid["slow_zones"]:
                grid["slow_zones"].remove(cell)

        state["path"] = []
        state["explored"] = []
        draw_grid()

    canvas.bind("<Button-1>", on_click)

    def result_line(name, result):
        if result["path"] is None:
            return name + " | Found: No | NO SOLUTION"
        text = name + " | Found: Yes"
        text += " | Cost: " + str(result["cost"])
        text += " | Length: " + str(len(result["path"]) - 1)
        text += " | Expanded: " + str(result["expanded"])
        text += " | Time: " + format(result["time"], ".4f") + " s"
        return text

    def run_algorithm(name):
        if name == "compare":
            result_a = astar_search(grid)
            result_u = ucs_search(grid)
            state["explored"] = result_a["explored"]
            state["path"] = result_a["path"] or []
            label.config(text=result_line("A* ", result_a) + "\n"
                         + result_line("UCS", result_u))
        else:
            if name == "astar":
                result = astar_search(grid)
                title = "A* "
            else:
                result = ucs_search(grid)
                title = "UCS"
            state["explored"] = result["explored"]
            state["path"] = result["path"] or []
            label.config(text=result_line(title, result))
        draw_grid()

    def clear_path():
        state["path"] = []
        state["explored"] = []
        label.config(text="Path cleared.")
        draw_grid()

    def reset_map():
        reset_grid(grid)
        clear_path()
        label.config(text="Map reset.")

    def set_mode(mode):
        state["mode"] = mode

    buttons = [
        ("Start", lambda: set_mode("start")),
        ("Goal", lambda: set_mode("goal")),
        ("Obstacle", lambda: set_mode("obstacle")),
        ("Slow Zone", lambda: set_mode("slow")),
        ("Erase", lambda: set_mode("erase")),
        ("Run A*", lambda: run_algorithm("astar")),
        ("Run UCS", lambda: run_algorithm("ucs")),
        ("Compare Both", lambda: run_algorithm("compare")),
        ("Clear Path", clear_path),
        ("Reset Map", reset_map),
    ]

    for i in range(len(buttons)):
        if i % 5 == 0:
            frame = tk.Frame(window)
            frame.pack(pady=3)
        text, function = buttons[i]
        tk.Button(frame, text=text, command=function).pack(side="left")

    label.pack(pady=5)
    draw_grid()
    window.mainloop()
