import random

def create_board(size, num_mines):
    board = [[' ' for _ in range(size)] for _ in range(size)]
    mines = set()
    while len(mines) < num_mines:
        x, y = random.randint(0, size - 1), random.randint(0, size - 1)
        mines.add((x, y))
    for x, y in mines:
        board[x][y] = 'M'
    return board, mines

def display_board(board, revealed):
    size = len(board)
    print("   " + " ".join(str(i) for i in range(size)))
    print("  +" + "-+" * size)
    for i in range(size):
        row = []
        for j in range(size):
            if revealed[i][j]:
                row.append(board[i][j])
            else:
                row.append('.')
        print(f"{i} |" + "|".join(row) + "|")
    print("  +" + "-+" * size)

def count_adjacent_mines(board, x, y):
    size = len(board)
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    count = 0
    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < size and 0 <= ny < size and board[nx][ny] == 'M':
            count += 1
    return count

def reveal(board, revealed, x, y):
    if revealed[x][y]:
        return
    revealed[x][y] = True
    if board[x][y] == 'M':
        return
    count = count_adjacent_mines(board, x, y)
    board[x][y] = str(count)
    if count == 0:
        size = len(board)
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < size and 0 <= ny < size:
                reveal(board, revealed, nx, ny)

def play_minesweeper(size=5, num_mines=5):
    board, mines = create_board(size, num_mines)
    revealed = [[False for _ in range(size)] for _ in range(size)]
    while True:
        display_board(board, revealed)
        try:
            x, y = map(int, input("Enter coordinates to reveal (row col): ").split())
            if (x, y) in mines:
                print("Game Over! You hit a mine.")
                break
            reveal(board, revealed, x, y)
            if all(revealed[i][j] or board[i][j] == 'M' for i in range(size) for j in range(size)):
                print("Congratulations! You cleared the board.")
                break
        except (ValueError, IndexError):
            print("Invalid input. Please enter valid coordinates.")

play_minesweeper()