import tkinter as tk
import random

from matplotlib.pylab import empty

SIZE = 4
FONT = ("Arial", 24, "bold")

COLORS = {
    0: ("#808080", "#776e65"),
    2: ("#eee4da", "#000000"),
    4: ("#F5F5DC", "#000000"),
    8: ("#f2b179", "#000000"),
    16: ("#f59563", "#000000"),
    32: ("#f67c5f", "#000000"),
    64: ("#f65e3b", "#000000"),
    128: ("#edcf72", "#000000"),
    256: ("#edcc61", "#000000"),
    512: ("#edc850", "#000000"),
    1024: ("#edc53f", "#000000"),
    2048: ("#edc22e", "#000000"),
}

class Game2048:
    def __init__(self, root):
        self.root = root
        self.root.title("2048")
        self.board = [[0]*SIZE for _ in range(SIZE)]
        self.cells = [[None]*SIZE for _ in range(SIZE)]
        self.score = 0
        self.high_score = 0  # placar máximo

       # Frame principal com fundo preto
        self.frame = tk.Frame(root, bg="#000000")
        self.frame.pack(padx=10, pady=10)

# Label do placar com fundo preto e letras brancas
        self.score_label = tk.Label(root, text=f"Pontuação: {self.score}",
                            font=("Arial", 18, "bold"),
                            bg="#000000", fg="white")
        self.score_label.pack(pady=5)

# Label do recorde também com fundo preto e letras brancas
        self.high_score_label = tk.Label(root, text=f"Recorde: {self.high_score}",
                                 font=("Arial", 18, "bold"),
                                 bg="#000000", fg="white")
        self.high_score_label.pack(pady=5)



        # Criar células
        for i in range(SIZE):
            for j in range(SIZE):
                cell = tk.Label(self.frame, text="", width=4, height=2,
                                font=FONT, bg="#cdc1b4", borderwidth=2, relief="ridge")
                cell.grid(row=i, column=j, padx=5, pady=5)
                self.cells[i][j] = cell

        self.add_number()
        self.add_number()
        self.update_board()

        # Bind das teclas
        self.root.bind("<Up>", lambda e: self.move("up"))
        self.root.bind("<Down>", lambda e: self.move("down"))
        self.root.bind("<Left>", lambda e: self.move("left"))
        self.root.bind("<Right>", lambda e: self.move("right"))

        def add_number(self):
         empty = [(i,j) for i in range(SIZE) for j in range(SIZE) if self.board[i][j]==0]
        if empty:
            i,j = random.choice(empty)
            self.board[i][j] = random.choice([2,4])

        def update_board(self):
         for i in range(SIZE):
            for j in range(SIZE):
                val = self.board[i][j]
                bg, fg = COLORS.get(val, ("#3c3a32", "#f9f6f2"))
                self.cells[i][j].config(text=str(val) if val!=0 else "", bg=bg, fg=fg)
        self.score_label.config(text=f"Pontuação: {self.score}")
        self.high_score_label.config(text=f"Recorde: {self.high_score}")

        def compress(self, line):
         new = [x for x in line if x!=0]
        for i in range(len(new)-1):
            if new[i]==new[i+1]:
                new[i]*=2
                self.score += new[i]
                new[i+1]=0
        new = [x for x in new if x!=0]
        return new+[0]*(SIZE-len(new))

        def move(self, direction):
         if direction=="left":
            new_board = [self.compress(row) for row in self.board]
         elif direction=="right":
            new_board = [list(reversed(self.compress(list(reversed(row))))) for row in self.board]
         elif direction=="up":
            transposed = list(map(list, zip(*self.board)))
            transposed = [self.compress(row) for row in transposed]
            new_board = list(map(list, zip(*transposed)))
         elif direction=="down":
            transposed = list(map(list, zip(*self.board)))
            transposed = [list(reversed(self.compress(list(reversed(row))))) for row in transposed]
            new_board = list(map(list, zip(*transposed)))
         else:
            return

        if new_board != self.board:
            self.board = new_board
            self.add_number()
            self.update_board()

            # Verifica se acabou o jogo
            if not self.can_move():
                self.game_over()

    def can_move(self):
        # Se houver célula vazia, ainda pode jogar
        for i in range(SIZE):
            for j in range(SIZE):
                if self.board[i][j] == 0:
                    return True
        # Se houver movimentos possíveis (mesmos números adjacentes)
        for i in range(SIZE):
            for j in range(SIZE-1):
                if self.board[i][j] == self.board[i][j+1]:
                    return True
        for i in range(SIZE-1):
            for j in range(SIZE):
                if self.board[i][j] == self.board[i+1][j]:
                    return True
        return False

        def game_over(self):
        # Atualiza recorde
         if self.score > self.high_score:
            self.high_score = self.score
        # Zera o jogo
        self.score = 0
        self.board = [[0]*SIZE for _ in range(SIZE)]
        self.add_number()
        self.add_number()
        self.update_board()

def main():
    root = tk.Tk()
    Game2048(root)
    root.mainloop()

if __name__ == "__main__":
    main()
