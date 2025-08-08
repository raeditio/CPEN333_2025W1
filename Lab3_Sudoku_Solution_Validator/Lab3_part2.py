#student name: Ryan Jung
#student number: 79324828

"""
The main program uses the Python's multiprocessing module to create 27 processes to check for validity of the puzzle.

1. use one process to check for the validity of one row (so 9 processes for the 9 rows)
2. use one process to check for the validity of one column (so 9 processes for the 9 columns)
3. use one process to check for the validity of one subgrid (so 9 processes for the 9 subgids)

Notes and Hints:

the order of printing though might be different in part2 (since it depends on how the processes are scheduled, it depends on the number of available CPU cores, ...).

use: import multiprocessing
use: multiprocessing.Process()
use: start() and join() methods
We are not using the Pool class in this lab, since it is a higher-level abstraction.
We are using procedural paradigm for the code in this lab to focus on multiprocessing (it would be easy to rewrite the code using OOP, if we wanted to). 
All child processes are non-daemonic.

Requirements:
1) you must use join() for every process created by the main process. This is to show the understanding of the correct placement for it and for readability.
2) you don't need to be concerned about the underlying hardware, but your program must be written in a way that uses the max number of available processors/cores of any machine it is running on. That is the whole point of using multiple processes in this lab,
3) follow the requested specification as usual (for example, do not use pools).
"""

import multiprocessing as mp


def checkColumn(puzzle: list, column: int):
    """ 
        param puzzle: a list of lists containing the puzzle 
        param column: the column to check (a value between 0 to 8)

        This function checks the indicated column of the puzzle, and 
        prints whether it is valid or not. 
        
        As usual, this function must not mutate puzzle 
    """
    column_list = []
    for i in range(9):
        column_list.append(puzzle[i][column])
    if len(column_list) == len(set(column_list)):
        print(f"Column {column} is valid")
    else:
        print(f"Column {column} is not valid")

def checkRow(puzzle: list, row: int):
    """ 
        param puzzle: a list of lists containing the puzzle 
        param row: the row to check (a value between 0 to 8)

        This function checks the indicated row of the puzzle, and 
        prints whether it is valid or not. 
        
        As usual, this function must not mutate puzzle 
    """
    row_list = puzzle[row]
    if len(row_list) == len(set(row_list)):
        print(f"Row {row} is valid")
    else:
        print(f"Row {row} is not valid")

def checkSubgrid(puzzle: list, subgrid: int):
    """ 
        param puzzle: a list of lists containing the puzzle 
        param subgrid: the subgrid to check (a value between 0 to 8)
        Subgrid numbering order:    0 1 2
                                    3 4 5
                                    6 7 8
        where each subgrid itself is a 3x3 portion of the original list
        
        This function checks the indicated subgrid of the puzzle, and 
        prints whether it is valid or not. 
        
        As usual, this function must not mutate puzzle 
    """
    subgrid_list = []
    for i in range(3):
        for j in range(3):
            subgrid_list.append(puzzle[i+3*(subgrid//3)][j+3*(subgrid%3)])
    if len(subgrid_list) == len(set(subgrid_list)):
        print(f"Subgrid {subgrid} is valid")
    else:
        print(f"Subgrid {subgrid} is not valid")


if __name__ == "__main__":
    test1 = [ [6, 2, 4, 5, 3, 9, 1, 8, 7],
              [5, 1, 9, 7, 2, 8, 6, 3, 4],
              [8, 3, 7, 6, 1, 4, 2, 9, 5],
              [1, 4, 3, 8, 6, 5, 7, 2, 9],
              [9, 5, 8, 2, 4, 7, 3, 6, 1],
              [7, 6, 2, 3, 9, 1, 4, 5, 8],
              [3, 7, 1, 9, 5, 6, 8, 4, 2],
              [4, 9, 6, 1, 8, 2, 5, 7, 3],
              [2, 8, 5, 4, 7, 3, 9, 1, 6]
            ]
    test2 = [ [6, 2, 4, 5, 3, 9 , 1, 8, 7],
              [5, 1, 9, 7, 2, 8, 6, 3, 4],
              [8, 3, 7, 6, 1, 4, 2, 9, 5 ],
              [6, 2, 4, 5, 3, 9 , 1, 8, 7],
              [5, 1, 9, 7, 2, 8, 6, 3, 4],
              [8, 3, 7, 6, 1, 4, 2, 9, 5 ],
              [6, 2, 4, 5, 3, 9 , 1, 8, 7],
              [5, 1, 9, 7, 2, 8, 6, 3, 4],
              [8, 3, 7, 6, 1, 4, 2, 9, 5 ]
            ]
    
    testcase = test1   #modify here for other testcases
    SIZE = 9
    processes = []

    for col in range(SIZE):  #checking all columns
        p = mp.Process(target=checkColumn, args=(testcase, col))
        processes.append(p)
        p.start()

    for row in range(SIZE):  #checking all rows
        p = mp.Process(target=checkRow, args=(testcase, row))
        processes.append(p)
        p.start()

    for subgrid in range(SIZE):   #checking all subgrids
        p = mp.Process(target=checkSubgrid, args=(testcase, subgrid))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()