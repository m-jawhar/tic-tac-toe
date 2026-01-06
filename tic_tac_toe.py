"""
Interactive Tic-Tac-Toe Game
A command-line game demonstrating object-oriented design and game logic.
Includes single-player mode with computer opponent.
"""

import random
import time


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

    def __init__(self, name, symbol, is_bot=False, difficulty="medium"):
        """Initialize a player with a name and symbol (X or O)."""
        self.name = name
        self.symbol = symbol
        self.wins = 0
        self.is_bot = is_bot
        self.difficulty = difficulty

    def __str__(self):
        """String representation of the player."""
        bot_tag = " [Bot]" if self.is_bot else ""
        return f"{self.name} ({self.symbol}){bot_tag}"


class TicTacToe:
    """Main game controller for Tic-Tac-Toe."""

    def __init__(self):
        """Initialize the game."""
        self.board = Board()
        self.players = []
        self.current_player_index = 0
        self.game_mode = None

    def setup_players(self):
        """Set up the two players."""
        print("=" * 40)
        print("  WELCOME TO TIC-TAC-TOE!")
        print("=" * 40)
        print()
        print("Select Game Mode:")
        print("  1. Single Player (vs Computer)")
        print("  2. Two Players")

        while True:
            mode = input("\nEnter your choice (1 or 2): ").strip()
            if mode in ["1", "2"]:
                self.game_mode = int(mode)
                break
            print("Invalid choice! Please enter 1 or 2.")

        print()
        player1_name = input("Enter your name: ").strip() or "Player 1"
        self.players.append(Player(player1_name, "X"))

        if self.game_mode == 1:
            # Single player - add computer opponent
            print("\nSelect Difficulty:")
            print("  1. Easy (Random moves)")
            print("  2. Medium (Balanced play)")
            print("  3. Hard (Unbeatable)")

            while True:
                diff = input("\nEnter difficulty (1-3): ").strip()
                if diff == "1":
                    difficulty = "easy"
                    break
                elif diff == "2":
                    difficulty = "medium"
                    break
                elif diff == "3":
                    difficulty = "hard"
                    break
                print("Invalid choice! Please enter 1, 2, or 3.")

            self.players.append(
                Player("Computer", "O", is_bot=True, difficulty=difficulty)
            )
        else:
            # Two players
            player2_name = input("Enter Player 2 name: ").strip() or "Player 2"
            self.players.append(Player(player2_name, "O"))

        print(f"\n{self.players[0]} will go first!")

    def get_current_player(self):
        """Get the player whose turn it is."""
        return self.players[self.current_player_index]

    def switch_player(self):
        """Switch to the other player."""
        self.current_player_index = 1 - self.current_player_index

    def get_computer_move_easy(self):
        """Get a random valid move for easy difficulty."""
        valid_moves = []
        for row in range(3):
            for col in range(3):
                if self.board.is_valid_move(row, col):
                    valid_moves.append((row, col))
        return random.choice(valid_moves) if valid_moves else None

    def get_computer_move_minimax(self, is_hard=True):
        """Get the best move using minimax algorithm."""
        # For medium difficulty, occasionally make random moves
        if not is_hard and random.random() < 0.3:
            return self.get_computer_move_easy()

        best_score = float("-inf")
        best_move = None
        computer_symbol = self.get_current_player().symbol
        opponent_symbol = "X" if computer_symbol == "O" else "O"

        for row in range(3):
            for col in range(3):
                if self.board.is_valid_move(row, col):
                    # Try this move
                    self.board.grid[row][col] = computer_symbol
                    score = self.minimax(0, False, computer_symbol, opponent_symbol)
                    self.board.grid[row][col] = " "

                    if score > best_score:
                        best_score = score
                        best_move = (row, col)

        return best_move

    def minimax(self, depth, is_maximizing, computer_symbol, opponent_symbol):
        """Minimax algorithm to find the best move."""
        winner = self.board.check_winner()

        # Terminal states
        if winner == computer_symbol:
            return 10 - depth
        elif winner == opponent_symbol:
            return depth - 10
        elif self.board.is_full():
            return 0

        if is_maximizing:
            max_score = float("-inf")
            for row in range(3):
                for col in range(3):
                    if self.board.is_valid_move(row, col):
                        self.board.grid[row][col] = computer_symbol
                        score = self.minimax(
                            depth + 1, False, computer_symbol, opponent_symbol
                        )
                        self.board.grid[row][col] = " "
                        max_score = max(max_score, score)
            return max_score
        else:
            min_score = float("inf")
            for row in range(3):
                for col in range(3):
                    if self.board.is_valid_move(row, col):
                        self.board.grid[row][col] = opponent_symbol
                        score = self.minimax(
                            depth + 1, True, computer_symbol, opponent_symbol
                        )
                        self.board.grid[row][col] = " "
                        min_score = min(min_score, score)
            return min_score

    def get_computer_move(self, player):
        """Get move from computer based on difficulty."""
        print(f"\n{player} is thinking...")
        time.sleep(0.8)  # Add a small delay for realism

        if player.difficulty == "easy":
            return self.get_computer_move_easy()
        elif player.difficulty == "medium":
            return self.get_computer_move_minimax(is_hard=False)
        else:  # hard
            return self.get_computer_move_minimax(is_hard=True)

    def get_move(self):
        """Get a valid move from the current player."""
        current_player = self.get_current_player()

        # If computer player, get computer move
        if current_player.is_bot:
            move = self.get_computer_move(current_player)
            if move:
                row, col = move
                print(f"{current_player} plays: {row + 1} {col + 1}")
            return move

        # Human player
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
