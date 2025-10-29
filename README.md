# Rule-Based AI for Tic-Tac-Toe

This project implements a smart AI that plays tic-tac-toe using strategic rules. The `play()` function analyzes the game board and decides the best move based on five priority strategies.

## How It Works

The AI follows a clear decision-making process:
1. **Win if possible** - Takes any move that wins the game immediately
2. **Block the opponent** - Prevents the opponent from winning on their next turn
3. **Take the center** - Occupies the strategic center position when available
4. **Take a corner** - Chooses corner positions for better winning opportunities
5. **Take any available spot** - Fills remaining positions when no strategic move is available

This rule-based approach makes the AI's decisions transparent and predictable, unlike machine learning where the decision-making process is learned from data.

## How to Use

The repository includes test cases that demonstrate the AI's decision-making:
- **Empty board test**: Shows the AI taking the center position
- **Winning move test**: Demonstrates the AI recognizing and taking a winning opportunity
- **Blocking test**: Shows the AI preventing the opponent from winning

To run the tests, simply execute the `tic_tac_toe.py` file in Python or Google Colab. The output will show which position (0-8) the AI chooses for each scenario.

## About This Project

This project was created as part of a Machine Learning core task by Kodecamp 5x, exploring the foundations of rule-based AI systems in game strategy.
