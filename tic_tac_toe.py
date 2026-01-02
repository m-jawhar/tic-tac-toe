"""
Interactive Tic-Tac-Toe Game
A command-line game demonstrating object-oriented design and game logic.
"""


class Board:
    """Represents the Tic-Tac-Toe game board."""

    def __init__(self):
        """Initialize an empty 3x3 board."""
        self.grid = [[" " for _ in range(3)] for _ in range(3)]
        self.size = 3

    def display(self):
        """Display the current state of the board."""
        print("\n")
        print("     1   2   3")
        print("   +---+---+---+")
        for i, row in enumerate(self.grid, 1):
            print(f" {i} | {row[0]} | {row[1]} | {row[2]} |")
            print("   +---+---+---+")
        print()

    def is_valid_move(self, row, col):
        """Check if a move is valid."""
        if row < 0 or row >= self.size or col < 0 or col >= self.size:
            return False
        return self.grid[row][col] == " "

    def make_move(self, row, col, symbol):
        """Place a symbol on the board."""
        if self.is_valid_move(row, col):
            self.grid[row][col] = symbol
            return True
        return False

    def is_full(self):
        """Check if the board is completely filled."""
        return all(cell != " " for row in self.grid for cell in row)

    def check_winner(self):
        """Check if there's a winner. Returns the winning symbol or None."""
        # Check rows
        for row in self.grid:
            if row[0] == row[1] == row[2] != " ":
                return row[0]

        # Check columns
        for col in range(self.size):
            if self.grid[0][col] == self.grid[1][col] == self.grid[2][col] != " ":
                return self.grid[0][col]

        # Check diagonals
        if self.grid[0][0] == self.grid[1][1] == self.grid[2][2] != " ":
            return self.grid[0][0]
        if self.grid[0][2] == self.grid[1][1] == self.grid[2][0] != " ":
            return self.grid[0][2]

        return None

    def reset(self):
        """Reset the board to empty state."""
        self.grid = [[" " for _ in range(3)] for _ in range(3)]


class Player:
    """Represents a player in the game."""

    def __init__(self, name, symbol):
        """Initialize a player with a name and symbol (X or O)."""
        self.name = name
        self.symbol = symbol
        self.wins = 0

    def __str__(self):
        """String representation of the player."""
        return f"{self.name} ({self.symbol})"


class TicTacToe:
    """Main game controller for Tic-Tac-Toe."""

    def __init__(self):
        """Initialize the game."""
        self.board = Board()
        self.players = []
        self.current_player_index = 0

    def setup_players(self):
        """Set up the two players."""
        print("=" * 40)
        print("  WELCOME TO TIC-TAC-TOE!")
        print("=" * 40)
        print()

        player1_name = input("Enter Player 1 name: ").strip() or "Player 1"
        self.players.append(Player(player1_name, "X"))

        player2_name = input("Enter Player 2 name: ").strip() or "Player 2"
        self.players.append(Player(player2_name, "O"))

        print(f"\n{self.players[0]} will go first!")

    def get_current_player(self):
        """Get the player whose turn it is."""
        return self.players[self.current_player_index]

    def switch_player(self):
        """Switch to the other player."""
        self.current_player_index = 1 - self.current_player_index

    def get_move(self):
        """Get a valid move from the current player."""
        current_player = self.get_current_player()

        while True:
            try:
                print(f"{current_player}'s turn")
                move = input("Enter your move (row col), e.g., '1 2': ").strip()

                if move.lower() == "quit":
                    return None

                parts = move.split()
                if len(parts) != 2:
                    print("Invalid input! Please enter row and column (e.g., '1 2')")
                    continue

                row, col = int(parts[0]) - 1, int(parts[1]) - 1

                if self.board.is_valid_move(row, col):
                    return row, col
                else:
                    print(
                        "Invalid move! That position is already taken or out of bounds."
                    )

            except (ValueError, IndexError):
                print("Invalid input! Please enter two numbers between 1 and 3.")

    def play_round(self):
        """Play a single round of the game."""
        self.board.reset()
        self.current_player_index = 0

        while True:
            self.board.display()

            # Get move from current player
            move = self.get_move()
            if move is None:
                return False  # User wants to quit

            row, col = move
            current_player = self.get_current_player()

            # Make the move
            self.board.make_move(row, col, current_player.symbol)

            # Check for winner
            winner_symbol = self.board.check_winner()
            if winner_symbol:
                self.board.display()
                print(f"🎉 {current_player} WINS! 🎉")
                current_player.wins += 1
                return True

            # Check for tie
            if self.board.is_full():
                self.board.display()
                print("It's a TIE! Well played!")
                return True

            # Switch to other player
            self.switch_player()

    def display_score(self):
        """Display the current score."""
        print("\n" + "=" * 40)
        print("  SCOREBOARD")
        print("=" * 40)
        for player in self.players:
            print(f"  {player.name}: {player.wins} win(s)")
        print("=" * 40 + "\n")

    def play(self):
        """Main game loop."""
        self.setup_players()

        while True:
            if not self.play_round():
                break  # User quit

            self.display_score()

            play_again = input("Play another round? (y/n): ").strip().lower()
            if play_again != "y":
                break

        print("\n" + "=" * 40)
        print("  FINAL SCORE")
        print("=" * 40)
        for player in self.players:
            print(f"  {player.name}: {player.wins} win(s)")
        print("=" * 40)
        print("\nThanks for playing! Goodbye! 👋")


def main():
    """Entry point for the game."""
    game = TicTacToe()
    game.play()


if __name__ == "__main__":
    main()
