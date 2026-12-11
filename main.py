# main.py
from game2dboard import Board
import logic
import scoreboard

game_over = False
scores = {}
names = {1: "", 2: ""}
b = None


def ask_names():
    """Prompts players for their names in the terminal before opening the window."""
    for player in (1, 2):
        default = "Red" if player == 1 else "Yellow"
        while True:
            raw = input(f"Name for {default}: ")
            name = scoreboard.clean_name(raw)
            if not name:
                name = default
            if player == 1 or name != names[1]:
                names[player] = name
                break
            print("Players must have different names. Try again.")


def draw_cell(row, col):
    """Updates a single cell on the GUI board based on logic.board."""
    val = logic.board[row][col]
    if val == 1:
        b[row][col] = "red"
    elif val == 2:
        b[row][col] = "yellow"
    else:
        b[row][col] = None


def show_status(text):
    """Displays status text in the output bar beneath the board."""
    b.print(text)


def show_scoreboard():
    """Displays the top 3 players in both the terminal and the GUI status bar."""
    best = scoreboard.top_players(scores, 3)
    if not best:
        show_status("No wins yet")
        return

    print("\n--- Top 3 Players ---")
    summary_parts = []
    for rank, (name, wins) in enumerate(best, start=1):
        print(f"{rank}. {name}: {wins}")
        summary_parts.append(f"{rank}.{name} ({wins})")
    print("---------------------\n")

    show_status("Top 3: " + " | ".join(summary_parts))


def play(col):
    """Executes one complete turn: drop, draw, and check win/draw."""
    global game_over

    player = logic.current_player
    row = logic.drop_piece(col)
    draw_cell(row, col)

    if logic.is_winning_move(row, col):
        game_over = True
        scoreboard.add_win(scores, names[player])
        scoreboard.save_scores(scores)
        show_status(f"{names[player]} wins! (s = scoreboard, r = rematch)")
    elif logic.is_draw():
        game_over = True
        show_status("Draw! (r = rematch)")
    else:
        colour = "red" if logic.current_player == 1 else "yellow"
        show_status(f"{names[logic.current_player]}'s turn ({colour})")


def on_click(button, row, col):
    """Handles mouse clicks on the board."""
    if game_over:
        return
    if not logic.is_valid_move(col):
        show_status("Column full")
        return
    play(col)


def on_key(key):
    """Handles keyboard shortcuts for rematch ('r') and scoreboard ('s')."""
    global game_over
    key = key.lower()

    if key == "r":
        logic.new_game()
        b.clear()
        game_over = False
        show_status(f"{names[1]}'s turn (red)")
    elif key == "s":
        show_scoreboard()


def setup():
    """Initializes scores, player names, and the game2dboard window."""
    global scores, b

    scores = scoreboard.load_scores()
    ask_names()

    b = Board(logic.ROWS, logic.COLS)
    b.title = "Connect Four"
    b.cell_size = 80
    b.cell_color = "#1E5AA8"  # Classic Connect Four blue board
    b.grid_color = "#133B70"
    b.create_output()

    b.on_mouse_click = on_click
    b.on_key_press = on_key

    logic.new_game()
    show_status(f"{names[1]}'s turn (red)")
    b.show()


if __name__ == "__main__":
    setup()
