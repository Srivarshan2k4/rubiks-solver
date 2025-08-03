import random
from cube import Cube

class Solver:
    def __init__(self, cube):
        self.cube = cube
        self.solution_steps = []  # list of moves to solve
        self.step_index = 0

    def scramble_cube(self):
        moves = ['U', 'U\'', 'D', 'D\'', 'L', 'L\'', 'R', 'R\'', 'F', 'F\'', 'B', 'B\'']
        scramble_moves = [random.choice(moves) for _ in range(20)]
        for move in scramble_moves:
            self.cube.move(move)
        self.solution_steps = []  # Clear any previous solution
        self.step_index = 0
        print("Scrambled with:", ' '.join(scramble_moves))

    def solve(self):
        """
        For now, this is a placeholder.
        Ideally, you would implement a solving algorithm here.
        This just demonstrates generating fake moves for visual testing.
        """
        # Dummy solution — replace with real logic
        self.solution_steps = ['U', 'R', 'U\'', 'R\'', 'F', 'F\'', 'L', 'L\'']
        self.step_index = 0
        print("Solution steps loaded:", self.solution_steps)

    def get_next_move(self):
        if self.step_index < len(self.solution_steps):
            move = self.solution_steps[self.step_index]
            self.cube.move(move)
            self.step_index += 1
            return move
        return None
