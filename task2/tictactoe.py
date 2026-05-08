import tkinter as tk
from tkinter import messagebox

# Game variables
board = [[' ' for _ in range(3)] for _ in range(3)]
buttons = [[None for _ in range(3)] for _ in range(3)]

player = ''
ai = ''

# Check winner
def check_winner():
    for row in board:
        if row[0] == row[1] == row[2] != ' ':
            return row[0]

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != ' ':
            return board[0][col]

    if board[0][0] == board[1][1] == board[2][2] != ' ':
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] != ' ':
        return board[0][2]

    return None


def is_draw():
    return all(cell != ' ' for row in board for cell in row)


# Minimax
def minimax(is_ai_turn):
    winner = check_winner()

    if winner == ai:
        return 1
    elif winner == player:
        return -1
    elif is_draw():
        return 0

    if is_ai_turn:
        best = -999
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = ai
                    score = minimax(False)
                    board[i][j] = ' '
                    best = max(best, score)
        return best
    else:
        best = 999
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = player
                    score = minimax(True)
                    board[i][j] = ' '
                    best = min(best, score)
        return best


# AI move
def ai_move():
    best_score = -999
    move = (0, 0)

    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = ai
                score = minimax(False)
                board[i][j] = ' '

                if score > best_score:
                    best_score = score
                    move = (i, j)

    return move


# Button click
def on_click(row, col):
    if board[row][col] != ' ':
        return

    board[row][col] = player
    buttons[row][col].config(text=player)

    if check_winner() == player:
        messagebox.showinfo("Game Over", "You Win!")
        root.quit()
        return

    if is_draw():
        messagebox.showinfo("Game Over", "Draw!")
        root.quit()
        return

    r, c = ai_move()
    board[r][c] = ai
    buttons[r][c].config(text=ai)

    if check_winner() == ai:
        messagebox.showinfo("Game Over", "AI Wins!")
        root.quit()
        return

    if is_draw():
        messagebox.showinfo("Game Over", "Draw!")
        root.quit()


# Setup GUI
root = tk.Tk()
root.title("Tic-Tac-Toe AI")

# Choose symbol
def set_symbol(choice):
    global player, ai
    player = choice
    ai = 'O' if player == 'X' else 'X'
    start_game()

def start_game():
    for widget in root.winfo_children():
        widget.destroy()

    for i in range(3):
        for j in range(3):
            btn = tk.Button(root, text=' ', font=('Arial', 20), width=5, height=2,
                            command=lambda r=i, c=j: on_click(r, c))
            btn.grid(row=i, column=j)
            buttons[i][j] = btn

    if player == 'O':
        r, c = ai_move()
        board[r][c] = ai
        buttons[r][c].config(text=ai)


# Start screen
tk.Label(root, text="Choose X or O", font=('Arial', 16)).pack()

tk.Button(root, text="Play as X", command=lambda: set_symbol('X')).pack()
tk.Button(root, text="Play as O", command=lambda: set_symbol('O')).pack()

root.mainloop()