# Connect Four

A two-player Connect Four game in Python, built with the `game2dboard` library. It was a group project (team of 6) for the Algorithms & Data Structures course at IE University.

## Features

- **2D-array board with column stacks:** the 6 × 7 board is a 2D list, and a `heights` array tracks how many pieces are in each column, so each column acts as a stack. Checking whether a move is valid and dropping a piece are both O(1).
- **Win check from the last piece:** after each move, `is_winning_move` only looks outward from the piece that was just placed, along the horizontal, the vertical and both diagonals, instead of scanning the whole board.
- **Hash-table scores saved to a file:** player wins are stored in a dictionary (a hash table) keyed by player name. The scores are loaded from `scores.txt` at startup and saved back to it after each win. If `scores.txt` doesn't exist yet, the game starts with an empty scoreboard and creates the file on the first win.
- **Max-heap top-3 ranking:** the scoreboard builds its own max-heap of (name, wins) pairs (`build_heap`, `sift_down`, `pop_max`) and pops the top 3 players from it. Ties are ranked alphabetically.

The code is split into these files:

| File | Responsibility |
|---|---|
| `logic.py` | Game rules: board, dropping pieces, turns, win and draw checks |
| `scoreboard.py` | Cleaning player names, hash-table scores, loading/saving `scores.txt`, max-heap top-3 ranking |
| `main.py` | Asking for player names, the `game2dboard` window, mouse clicks and key presses |
| `make_images.py` | Optional helper that uses Pillow to draw the red and yellow piece images (80 × 80 px circles on a transparent background) and save them as `img/red.png` and `img/yellow.png`. The images are already included, so you only need this to regenerate them. |

## How to run

```bash
pip install -r requirements.txt
python main.py
```

1. Enter a name for Red and a name for Yellow in the terminal. Leaving a name blank uses "Red" or "Yellow", and the two names must be different.
2. Click a column in the window to drop a piece.
3. Press **S** to show the top-3 scoreboard, or **R** for a rematch.

To regenerate the piece images:

```bash
python make_images.py
```

## Credits

Built as a 6-person group project for the Algorithms & Data Structures course at IE University (BCSAI), autumn 2026.

## Licence

MIT. See [LICENSE](LICENSE).
