def is_safe(board, row, col, n):
    # Check left row
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Upper diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Lower diagonal
    i, j = row, col
    while j >= 0 and i < n:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True

def solve_nqueens(board, col, n):
    if col >= n:
        return True

    for row in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1

            if solve_nqueens(board, col + 1, n):
                return True

            board[row][col] = 0  # backtrack

    return False

def print_board(board, n):
    for i in range(n):
        row = ""
        for j in range(n):
            row += "Q " if board[i][j] == 1 else ". "
        print(row)
    print()

n = int(input("Enter value of N: "))
board = [[0] * n for _ in range(n)]

if solve_nqueens(board, 0, n):
    print("\nSolution for", n, "Queens:")
    print_board(board, n)
else:
    print("No solution exists!")
