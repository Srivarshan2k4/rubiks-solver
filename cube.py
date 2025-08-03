# cube.py
import random

class Cube:
    def __init__(self):
        self.faces = {
            'U': [['W'] * 3 for _ in range(3)],
            'D': [['Y'] * 3 for _ in range(3)],
            'F': [['G'] * 3 for _ in range(3)],
            'B': [['B'] * 3 for _ in range(3)],
            'L': [['O'] * 3 for _ in range(3)],
            'R': [['R'] * 3 for _ in range(3)],
        }
        self.move_history = []

    def rotate_face_cw(self, face):
        self.faces[face] = [list(row) for row in zip(*self.faces[face][::-1])]

    def rotate_face_ccw(self, face):
        self.faces[face] = [list(row) for row in zip(*self.faces[face])][::-1]

    def move(self, move):
        self.move_history.append(move)
        if move == 'U':
            self.rotate_face_cw('U')
            self.faces['F'][0], self.faces['R'][0], self.faces['B'][0], self.faces['L'][0] = \
                self.faces['R'][0][:], self.faces['B'][0][:], self.faces['L'][0][:], self.faces['F'][0][:]
        elif move == "U'":
            self.rotate_face_ccw('U')
            self.faces['F'][0], self.faces['L'][0], self.faces['B'][0], self.faces['R'][0] = \
                self.faces['L'][0][:], self.faces['B'][0][:], self.faces['R'][0][:], self.faces['F'][0][:]
        # Extend other moves if needed

    def get_face_colors(self, face):
        return self.faces[face]

    def scramble(self, moves=20):
        possible_moves = ['U', "U'"]
        scramble_moves = [random.choice(possible_moves) for _ in range(moves)]
        for move in scramble_moves:
            self.move(move)
        return scramble_moves

    def reset(self):
        self.__init__()

    def get_next_move(self):
        if self.move_history:
            return self.move_history[-1]
        return 'Solved!'
