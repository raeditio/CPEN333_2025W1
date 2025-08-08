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
    print("You play X (first move) and computer plays O.")
    print("Computer plays randomly, not strategically.")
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
    # take input from the player
    playerMove = input("Next move for X (state a valid cell num): ")
    
    # check if the input is valid
    validMove = False
    while validMove == False:
        # check if the input is an integer
        if not playerMove.isdigit():
            print("Must be an integer")
        # check if the input is between 0 and 8
        elif int(playerMove) < 0 or int(playerMove) > 8:
            print("Must enter a valid cell number")
        # check if the input is already played
        elif int(playerMove) in played:
            print("Must enter a valid cell number")
        else:
            validMove = True
        
        # if the input is not valid, ask for a new input
        if not validMove:
            playerMove = input("> Next move for X (state a valid cell num): ")
    
    # update the board and add the cell to the played set
    playerMove = int(playerMove)
    board[playerMove] = 'X'
    played.add(playerMove)
    print("You chose cell", playerMove)
    printBoard()
    pass #To Implement

def computerNextMove() -> None:
    """ Computer randomly chooses a valid cell, 
        and prints the info and the updated board 
    """
    # computer move is randomly chosen
    computerMove = random.randint(0, 8)
    # check if the cell is already played
    while computerMove in played:
        computerMove = random.randint(0, 8)
    
    # update the board and add the cell to the played set
    board[computerMove] = 'O'
    played.add(computerMove)
    print("Computer chose cell", computerMove)
    printBoard()
    pass #To Implement

def hasWon(who: str) -> bool:
    """ returns True if who (being passed 'X' or 'O') has won, False otherwise """
    # win conditions
    win_conditions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)              # Diagonals
    ]
    # if any of the win conditions are met, return True
    return any(board[a] == board[b] == board[c] == who for a, b, c in win_conditions)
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
    while True:
        playerNextMove()            # X starts first
        if(terminate('X')): break   # if X won or a draw, print message and terminate
        computerNextMove()          # computer plays O
        if(terminate('O')): break   # if O won or a draw, print message and terminate