# student name: Ryan Jung
# student number: 7932482

# A command-line Tic-Tac-Toe game 
import random

board = [' '] * 9 # A list of 9 strings, one for each cell, 
                  # will contain ' ' or 'X' or 'O'
played = set()    # A set to keep track of the played cells 

def init() -> None:
    """ prints the banner messages 
        and prints the intial board on the screen
    """
    print("Welcome to Tic-Tac-Toe!")
    print("You play X and computer plays O.")
    print("Advanced Level: Computer plays strategically.")
    printBoard()

def printBoard() -> None:
    """ prints the board on the screen based on the values in the board list """
    print(f" {board[0]}| {board[1]} | {board[2]}    0 | 1 | 2")
    print("--+---+--    --+---+--")
    print(f" {board[3]}| {board[4]} | {board[5]}    3 | 4 | 5")
    print("--+---+--    --+---+--")
    print(f" {board[6]}| {board[7]} | {board[8]}    6 | 7 | 8")
    pass #To Implement


def playerNextMove() -> None:
    """ prompts the player for a valid cell number, 
        and prints the info and the updated board;
        error checks that the input is a valid cell number 
    """
    playerMove = input("Next move for X (state a valid cell num): ")
    
    validMove = False
    while validMove == False:
        if not playerMove.isdigit():
            print("Must be an integer")
        elif int(playerMove) < 0 or int(playerMove) > 8:
            print("Must enter a valid cell number")
        elif int(playerMove) in played:
            print("Must enter a valid cell number")
        else:
            validMove = True
        
        if not validMove:
            playerMove = input("> Next move for X (state a valid cell num): ")
    
    playerMove = int(playerMove)
    board[playerMove] = 'X'
    played.add(playerMove)
    print("You chose cell", playerMove)
    printBoard()
    pass #To Implement

def computerNextMove() -> None:
    """ Computer strategically chooses a valid cell, 
        and prints the info and the updated board 
    """
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]               # Diagonals
    ]
    # Logic to win or block the player
    def winOrBlock(who: str) -> int:
        """Check if either the computer can win in the next move or block the player from winning in the next move

        Args:
            who (str): 'O' or 'X'

        Returns:
            int: the cell number to play in
        """
        for a, b, c in win_conditions:
            # Check for two matching cells (a, b, or c) and an empty third cell to complete
            if board[a] == board[b] == who and board[c] == ' ' and c not in played:
                return c
            if board[b] == board[c] == who and board[a] == ' ' and a not in played:
                return a
            if board[a] == board[c] == who and board[b] == ' ' and b not in played:
                return b
        
        return -1
    
    # Check if either computer can win in the next move
    computerMove = winOrBlock('O')
    if computerMove == -1:
        # Check if either player can win in the next move
        computerMove = winOrBlock('X')
        
    if computerMove == -1:
        ### Logic if computer plays first
        # First move
        if len(played) == 0:
            # Choose a corner
            computerMove = random.choice([[0, 2, 6, 8]])
        # Second move
        elif len(played) == 2:
            # If player chose the center
            playerMove = next((i for i, x in enumerate(board) if x == 'X'), -1)
            if playerMove == 4:
                # Take the opposing corner or non-adjacent edge
                if board[0] == 'O':
                    computerMove = random.choice([i for i in [8, 5, 7] if i not in played])
                elif board[2] == 'O':
                    computerMove = random.choice([i for i in [6, 3, 7] if i not in played])
                elif board[6] == 'O':
                    computerMove = random.choice([i for i in [2, 1, 5] if i not in played])
                elif board[8] == 'O':
                    computerMove = random.choice([i for i in [0, 1, 3] if i not in played])
            # If player did not choose the center
            else:
                # Take any corner with an empty space between the two O's
                # Use the playerMove to determine where the computer should play to get empty space
                if board[0] == 'O':
                    match playerMove:
                        case 1:
                            computerMove = random.choice([i for i in [6, 8] if i not in played])
                        case 3:
                            computerMove = random.choice([i for i in [2, 8] if i not in played])
                        case _:
                            computerMove = random.choice([i for i in [2, 6, 8] if i not in played])
                elif board[2] == 'O':
                    match playerMove:
                        case 1:
                            computerMove = random.choice([i for i in [6, 8] if i not in played])
                        case 5:
                            computerMove = random.choice([i for i in [0, 6] if i not in played])
                        case _:
                            computerMove = random.choice([i for i in [0, 6, 8] if i not in played])
                elif board[6] == 'O':
                    match playerMove:
                        case 3:
                            computerMove = random.choice([i for i in [2, 8] if i not in played])
                        case 7:
                            computerMove = random.choice([i for i in [0, 2] if i not in played])
                        case _:
                            computerMove = random.choice([i for i in [0, 2, 8] if i not in played])
                elif board[8] == 'O':
                    match playerMove:
                        case 5:
                            computerMove = random.choice([i for i in [0, 6] if i not in played])
                        case 7:
                            computerMove = random.choice([i for i in [0, 2] if i not in played])
                        case _:
                            computerMove = random.choice([i for i in [0, 2, 6] if i not in played])
            
        # Third move
        # Place third move so there are two possibilities to win
        elif len(played) == 4:
            for a, b, c in win_conditions:
                if board[a] == 'O' and board[b] == 'O' and board[c] == ' ':
                    for x, y, z in win_conditions:
                        if (x != a or y != b or z != c) and board[x] == ' ' and (x == a or y == b or z == c):
                            computerMove = c
                            break
                if computerMove != -1:
                    break
        
        # If player plays first
        # First move
        elif len(played) == 1:
            # Take the center if available
            if board[4] == ' ':
                computerMove = 4
            # Otherwise take a corner
            else:
                computerMove = random.choice([0, 2, 6, 8])
                
        # Second move
        # If computer took the center, take an edge
        elif len(played) == 3 and board[4] == 'O':
            computerMove = random.choice([i for i in [1, 3, 5, 7] if i not in played])
        else:
            # Choose a random cell
            computerMove = random.choice([i for i in range(9) if i not in played])
    
    board[computerMove] = 'O'
    played.add(computerMove)
    print("Computer chose cell", computerMove)
    printBoard()
    pass #To Implement

def hasWon(who: str) -> bool:
    """ returns True if who (being passed 'X' or 'O') has won, False otherwise """
    win = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)              # Diagonals
    ]
    return any(board[a] == board[b] == board[c] == who for a, b, c in win)
    pass #To Implement

def terminate(who: str) -> bool:
    """ returns True if who (being passed 'X' or 'O') has won or if it's a draw, False otherwise;
        it also prints the final messages:
                "You won! Thanks for playing." or 
                "You lost! Thanks for playing." or 
                "A draw! Thanks for playing."  
    """
    if hasWon(who):
        if who == 'X':
            print("You won! Thanks for playing.")
        else:
            print("You lost! Thanks for playing.")
        return True

    if len(played) == 9:  # All cells are played but no winner
        print("A draw! Thanks for playing.")
        return True

    return False
    pass #To Implement

if __name__ == "__main__":
    # Use as is. 
    init()
    # Use a random 50-50 chance to decide who goes first
    if random.choice([True, False]):
        print("Computer starts first.")
        computerNextMove()
    else:
        print("You start first.")
    while True:
        playerNextMove()
        if(terminate('X')): break   # if X won or a draw, print message and terminate
        computerNextMove()          # computer plays O
        if(terminate('O')): break   # if O won or a draw, print message and terminate