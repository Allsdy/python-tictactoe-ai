import tkinter as tk
from tkinter import messagebox
import random
from typing import List, Optional, Tuple

class TicTacToeApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Tic-Tac-Toe AI Challenge")
        
        # Game State
        self.current_player = 'X'
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.game_mode = 'two_players'  # Options: 'two_players', 'random_computer', 'strong_computer'
        self.buttons: List[List[tk.Button]] = []

        # UI Setup
        self.create_widgets()
        
    def create_widgets(self):
        # Create Grid Buttons
        for r in range(3):
            row_buttons = []
            for c in range(3):
                button = tk.Button(self.root, text=" ", font=("Arial", 24), width=5, height=2,
                                   command=lambda r=r, c=c: self.on_click(r, c))
                button.grid(row=r, column=c)
                row_buttons.append(button)
            self.buttons.append(row_buttons)

        # Control Panel
        control_frame = tk.Frame(self.root)
        control_frame.grid(row=3, column=0, columnspan=3, pady=10)

        tk.Button(control_frame, text="Reset Game", font=("Arial", 12), 
                  command=self.reset_board).pack(side=tk.TOP, fill=tk.X, pady=5)

        tk.Button(control_frame, text="2 Players", command=lambda: self.change_mode('two_players')).pack(side=tk.LEFT)
        tk.Button(control_frame, text="Easy AI", command=lambda: self.change_mode('random_computer')).pack(side=tk.LEFT)
        tk.Button(control_frame, text="Hard AI (Minimax)", command=lambda: self.change_mode('strong_computer')).pack(side=tk.LEFT)

    def reset_board(self):
        self.current_player = 'X'
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text=" ", state=tk.NORMAL, bg="SystemButtonFace")

    def change_mode(self, new_mode: str):
        self.game_mode = new_mode
        self.reset_board()
        messagebox.showinfo("Mode Changed", f"Game mode set to: {new_mode.replace('_', ' ').title()}")

    def check_winner(self, board_state: List[List[str]]) -> Optional[str]:
        # Check rows, columns and diagonals
        for i in range(3):
            if board_state[i][0] == board_state[i][1] == board_state[i][2] != ' ':
                return board_state[i][0]
            if board_state[0][i] == board_state[1][i] == board_state[2][i] != ' ':
                return board_state[0][i]
        
        if board_state[0][0] == board_state[1][1] == board_state[2][2] != ' ':
            return board_state[0][0]
        if board_state[0][2] == board_state[1][1] == board_state[2][0] != ' ':
            return board_state[0][2]
        
        return None

    def check_full(self, board_state: List[List[str]]) -> bool:
        return all(cell != ' ' for row in board_state for cell in row)

    def on_click(self, r: int, c: int):
        if self.board[r][c] == ' ':
            self.make_move(r, c, self.current_player)
            
            if self.handle_game_end():
                return

            self.current_player = 'O' if self.current_player == 'X' else 'X'

            # AI Turn
            if self.game_mode != 'two_players' and self.current_player == 'O':
                self.root.after(500, self.ai_move) # Small delay for UX

    def make_move(self, r: int, c: int, player: str):
        self.board[r][c] = player
        self.buttons[r][c].config(text=player, disabledforeground="black")

    def handle_game_end(self) -> bool:
        winner = self.check_winner(self.board)
        if winner:
            self.highlight_winner(winner)
            messagebox.showinfo("Game Over", f"Player {winner} wins!")
            self.disable_buttons()
            return True
        elif self.check_full(self.board):
            messagebox.showinfo("Game Over", "It's a draw!")
            self.disable_buttons()
            return True
        return False

    def disable_buttons(self):
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(state=tk.DISABLED)

    def highlight_winner(self, winner):
        # Optional: Add logic here to turn winning buttons green
        pass

    def ai_move(self):
        if self.game_mode == 'random_computer':
            self.random_computer_move()
        elif self.game_mode == 'strong_computer':
            self.strong_computer_move()
        
        if not self.handle_game_end():
            self.current_player = 'X'

    def random_computer_move(self):
        empty_cells = [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == ' ']
        if empty_cells:
            r, c = random.choice(empty_cells)
            self.make_move(r, c, 'O')

    def strong_computer_move(self):
        best_score = -float('inf')
        best_move = None
        
        for r in range(3):
            for c in range(3):
                if self.board[r][c] == ' ':
                    self.board[r][c] = 'O'
                    score = self.minimax(self.board, False)
                    self.board[r][c] = ' '
                    if score > best_score:
                        best_score = score
                        best_move = (r, c)
        
        if best_move:
            self.make_move(best_move[0], best_move[1], 'O')

    def minimax(self, board, is_maximizing):
        winner = self.check_winner(board)
        if winner == 'O': return 1
        if winner == 'X': return -1
        if self.check_full(board): return 0

        if is_maximizing:
            best_score = -float('inf')
            for r in range(3):
                for c in range(3):
                    if board[r][c] == ' ':
                        board[r][c] = 'O'
                        score = self.minimax(board, False)
                        board[r][c] = ' '
                        best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for r in range(3):
                for c in range(3):
                    if board[r][c] == ' ':
                        board[r][c] = 'X'
                        score = self.minimax(board, True)
                        board[r][c] = ' '
                        best_score = min(score, best_score)
            return best_score

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeApp(root)
    root.mainloop()