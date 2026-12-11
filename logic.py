# logic.py

ROWS = 6
COLS = 7
EMPTY = 0

# Shared state
board = [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]
heights = [0] * COLS
current_player = 1


def new_game():
    """Resets the board, column heights, and sets player 1 to start."""
    global current_player
    for r in range(ROWS):
        for c in range(COLS):
            board[r][c] = EMPTY
    for c in range(COLS):
        heights[c] = 0
    current_player = 1


def is_valid_move(col):
    """Returns True if col is within 0-6 and the column is not full."""
    return 0 <= col < COLS and heights[col] < ROWS


def switch_player():
    """Alternates current_player between 1 and 2."""
    global current_player
    current_player = 2 if current_player == 1 else 1


def drop_piece(col):
    """Pushes the current player's piece onto the column stack and switches turns."""
    row = ROWS - 1 - heights[col]
    board[row][col] = current_player
    heights[col] += 1
    switch_player()
    return row


def count_direction(row, col, dr, dc):
    """Counts matching pieces in a straight line from (row, col), excluding itself."""
    colour = board[row][col]
    count = 0
    r = row + dr
    c = col + dc

    while 0 <= r < ROWS and 0 <= c < COLS and board[r][c] == colour:
        count += 1
        r += dr
        c += dc

    return count


def is_winning_move(row, col):
    """Checks horizontal, vertical, and both diagonals through the last placed piece."""
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    for dr, dc in directions:
        total = (
            1
            + count_direction(row, col, dr, dc)
            + count_direction(row, col, -dr, -dc)
        )
        if total >= 4:
            return True
    return False


def is_draw():
    """Returns True when all columns have reached max height."""
    return all(h == ROWS for h in heights)
