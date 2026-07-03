import tkinter as tk
from tkinter import messagebox

# Initialize board
board = [" " for _ in range(9)]
current_player = "O"  # Human starts

# Check winner
def check_winner(b):
    win_conditions = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for i, j, k in win_conditions:
        if b[i] == b[j] == b[k] and b[i] != " ":
            return b[i]
    return None

def is_draw(b):
    return " " not in b

def available_moves(b):
    return [i for i in range(9) if b[i] == " "]

# Minimax algorithm
def minimax(b, is_maximizing):
    winner = check_winner(b)
    if winner == "X":
        return 1
    elif winner == "O":
        return -1
    elif is_draw(b):
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for move in available_moves(b):
            b[move] = "X"
            score = minimax(b, False)
            b[move] = " "
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for move in available_moves(b):
            b[move] = "O"
            score = minimax(b, True)
            b[move] = " "
            best_score = min(score, best_score)
        return best_score

# AI move
def ai_move():
    best_score = -float('inf')
    move = None

    for m in available_moves(board):
        board[m] = "X"
        score = minimax(board, False)
        board[m] = " "
        if score > best_score:
            best_score = score
            move = m

    if move is not None:
        board[move] = "X"
        buttons[move].config(text="X", state="disabled")

# Handle button click
def on_click(i):
    global current_player

    if board[i] == " ":
        board[i] = "O"
        buttons[i].config(text="O", state="disabled")

        winner = check_winner(board)
        if winner or is_draw(board):
            end_game(winner)
            return

        # AI turn
        ai_move()

        winner = check_winner(board)
        if winner or is_draw(board):
            end_game(winner)

# End game
def end_game(winner):
    if winner == "X":
        messagebox.showinfo("Game Over", "AI wins!")
    elif winner == "O":
        messagebox.showinfo("Game Over", "You win!")
    else:
        messagebox.showinfo("Game Over", "It's a draw!")

    reset_game()

# Reset
def reset_game():
    global board
    board = [" " for _ in range(9)]
    for btn in buttons:
        btn.config(text=" ", state="normal")

# GUI setup
root = tk.Tk()
root.title("Tic Tac Toe - Minimax AI")

buttons = []

for i in range(9):
    btn = tk.Button(root, text=" ", font=("Arial", 24), width=5, height=2,
                    command=lambda i=i: on_click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

root.mainloop()