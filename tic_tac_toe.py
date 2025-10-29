def play(board):
    """
    Rule-based AI to play tic-tac-toe
    
    Args:
        board: List of 9 strings containing 'x', 'o', or ''
        
    Returns:
        Integer from 0-8 representing the position to play
    """
    
    # Define all possible winning lines
    winning_lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    
    # Figure out whose turn it is (X goes first)
    x_count = board.count('x')
    o_count = board.count('o')
    
    if x_count == o_count:
        current_player = 'x'
    else:
        current_player = 'o'
    
    # Figure out who the opponent is
    if current_player == 'x':
        opponent = 'o'
    else:
        opponent = 'x'
    
    # Priority 1: Check if I can win on this move
    for line in winning_lines:
        values = [board[line[0]], board[line[1]], board[line[2]]]
        
        # If I have 2 pieces on this line and 1 empty spot, win!
        if values.count(current_player) == 2 and values.count('') == 1:
            for position in line:
                if board[position] == '':
                    return position
    
    # Priority 2: Block opponent from winning
    for line in winning_lines:
        values = [board[line[0]], board[line[1]], board[line[2]]]
        
        # If opponent has 2 pieces on this line and 1 empty spot, block!
        if values.count(opponent) == 2 and values.count('') == 1:
            for position in line:
                if board[position] == '':
                    return position
    
    # Priority 3: Take center if available
    if board[4] == '':
        return 4
    
    # Priority 4: Take a corner if available
    corners = [0, 2, 6, 8]
    for corner in corners:
        if board[corner] == '':
            return corner
    
    # Priority 5: Take any available spot
    for i in range(9):
        if board[i] == '':
            return i


# Example usage and testing
if __name__ == "__main__":
    # Test case 1: Empty board (X's first move)
    test_board1 = ['', '', '', '', '', '', '', '', '']
    print(f"Empty board - X plays at: {play(test_board1)}")
    
    # Test case 2: X can win
    test_board2 = ['x', 'x', '', 'o', 'o', '', '', '', '']
    print(f"X can win - plays at: {play(test_board2)}")
    
    # Test case 3: Must block O from winning
    test_board3 = ['', 'x', 'x', 'o', '', '', '', '', '']
    print(f"O must block - plays at: {play(test_board3)}")
