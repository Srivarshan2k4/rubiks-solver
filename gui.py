import tkinter as tk
from cube import Cube
from solver import Solver

class CubeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Rubik's Cube Solver")

        self.cube = Cube()
        self.solver = Solver(self.cube)

        self.color_map = {
            'W': 'white', 'Y': 'yellow',
            'R': 'red',   'O': 'orange',
            'G': 'green', 'B': 'blue'
        }

        self.canvas = tk.Canvas(root, width=400, height=300, bg='gray20')
        self.canvas.pack()

        self.canvas_items = {}
        self.draw_cube()

        # Buttons
        button_frame = tk.Frame(root, bg="gray20")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Scramble", command=self.scramble).grid(row=0, column=0, padx=10)
        tk.Button(button_frame, text="Reset", command=self.reset).grid(row=0, column=1, padx=10)
        tk.Button(button_frame, text="Next Move", command=self.next_move).grid(row=0, column=2, padx=10)
        tk.Button(button_frame, text="Auto Solve", command=self.auto_solve).grid(row=0, column=3, padx=10)

    def draw_cube(self):
        size = 30
        spacing = 5
        offset_x, offset_y = 150, 20
        face_order = ['U', 'L', 'F', 'R', 'B', 'D']
        positions = {
            'U': (size * 3 + spacing, 0),
            'L': (0, size * 3 + spacing),
            'F': (size * 3 + spacing, size * 3 + spacing),
            'R': (size * 6 + spacing * 2, size * 3 + spacing),
            'B': (size * 9 + spacing * 3, size * 3 + spacing),
            'D': (size * 3 + spacing, size * 6 + spacing * 2)
        }

        for face in face_order:
            x_offset, y_offset = positions[face]
            self.canvas_items[face] = []
            for i in range(3):
                row = []
                for j in range(3):
                    x1 = offset_x + x_offset + j * (size + spacing)
                    y1 = offset_y + y_offset + i * (size + spacing)
                    rect = self.canvas.create_rectangle(x1, y1, x1 + size, y1 + size, fill="gray", outline="black")
                    row.append(rect)
                self.canvas_items[face].append(row)

        self.update_cube_display()

    def update_cube_display(self):
        for face, grid in self.canvas_items.items():
            for i in range(3):
                for j in range(3):
                    color_letter = self.cube.faces[face][i][j]
                    color = self.color_map.get(color_letter, "gray")
                    self.canvas.itemconfig(grid[i][j], fill=color)

    def scramble(self):
        self.solver.scramble_cube()
        self.update_cube_display()

    def reset(self):
        self.cube = Cube()
        self.solver = Solver(self.cube)
        self.update_cube_display()

    def next_move(self):
        move = self.solver.get_next_move()
        if move:
            print("Applied move:", move)
        self.update_cube_display()

    def auto_solve(self):
        self.solver.solve()
        self.apply_solution_steps()

    def apply_solution_steps(self):
        if self.solver.step_index < len(self.solver.solution_steps):
            move = self.solver.solution_steps[self.solver.step_index]
            self.cube.move(move)
            self.solver.step_index += 1
            self.update_cube_display()
            self.root.after(400, self.apply_solution_steps)  # Delay next step

if __name__ == "__main__":
    root = tk.Tk()
    gui = CubeGUI(root)
    root.mainloop()
