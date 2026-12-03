"""
___________________________________________________________________________________________
| This is my flower box for...         BATTLE SHIPS                                      |
|________________________________________________________________________________________|
| Name: Harold Chiles                                                                    |
| Description: A two-player 5x5 Battleship game where players take turns firing at       |
|              each other's hidden ships until 5 ships are sunk or 20 turns pass.        |
|                                                                                        |
|   Errors: same name doesn't work                                                       |
|                                                                                        |
| Author: Harold Chiles                                                                  |
| Log: 1.0 - 11/30/2026 Created the code                                                 |
|      1.1 - 12/1/2026 Edited documentation and added replay                             |
|      1.2 - 12/1/2026 Fixed turn-20 score bug, screen-clear pause, and replay loop      |
|      1.3 - 12/1/2026 Added documentation                                      |
|________________________________________________________________________________________|
"""

import random


def create_boards():
    """Description: Creates and returns a blank 5x5 game board filled with empty spaces.

    Args:
        None

    Returns:
        a 5x5 2D list representing an empty board.
    """
    
    return [['-','-','-','-','-'],
            ['-','-','-','-','-'],
            ['-','-','-','-','-'],
            ['-','-','-','-','-'],
            ['-','-','-','-','-']]

def print_board(board):
    """
    Description: Prints each row of the given 5x5 game board to the console.

    Args:
        board: The 5x5 board to display.

    Returns:
        None
    """

    for row in board:                               #prints the rows out one at a time so it looks formal
        print(row)

def check_availability(board,final_row,final_col):
    """
    Description: Checks if the space the user wants to attack is within bounds and has not been attacked yet.

    Args:
        board: The player's tracker board to make sure there are no duplicates.
        final_row: The row index 0-4 to check.
        final_col: The column index 0-4 to check.

    Returns:
        True if the spot is valid and open ('-') so it can be attacked, and False if out of bounds or already attacked.
    """

    if final_row < 0 or final_row >= 5 or final_col < 0 or final_col >= 5:
        return False                                                                        #this basically says if the user input is out of the range then the input has to be done again.

    if board[final_row][final_col] == '-':
        return True                                                             #this checks the space and if it is open then it returns that the space is available.

    else:
        return False                                                                #for any other case it is returned as false. This is a safety net such as spot was already attacked.
    
def fire_away():
    """
    Description: Prompts the current player for a row and column to attack and makes sure the input is valid.

    Args:
        None

    Returns:
        final_row and final_col as integers representing which row and col the user will attack.
    """

    while True:                     #to keep asking until valid numbers are entered.

        try:

            user_row = int(input("what row do you want to attack. 1-5 .  "))
            user_col = int(input("what column do you want to attack. 1-5 .  "))

        
            if 1 <= user_row <= 5 and 1<= user_col <= 5:
                final_row = user_row - 1
                final_col = user_col - 1
                return final_row, final_col                 #the lines above convert the user language into numbers the computer can understand

            else:
                print("please print a number. Don't be annoying.")
        
        except ValueError:                               #cathes letters and other non-integer inputs
            print("please only use numbers bro. ")
        


def check_my_6(opponent_home, user_tracker, final_row, final_col):
    """Description: 
      Checks whether the player's shot hit an enemy ship and updates both boards.

    Args:
        opponent_home: The opponent's home board containing hidden ships.
        user_tracker: The active player's tracker board for recording shots.
        final_row: the row the user wanted to attack
        final_col: the column the user wanted to attack

    Returns:
        None
    """

    if opponent_home[final_row][final_col] == "🚢":
        print("hit")
        user_tracker[final_row][final_col] = "💣"                           #mark it as a bomb on the current player's tracker board
        opponent_home[final_row][final_col] = "💣"                          #mark it as a bomb on the opponent's home board to signify a destroyed ship

    else:
        print("You missed. Don't fail on the next one. ")
        user_tracker[final_row][final_col] = "🌊"                       #mark on user as a miss on said spot
        opponent_home[final_row][final_col] = "🌊"                      #mark on opponent home as the opponent miss for said spot


def deploy_ships(board):
    """Description: Randomly places 5 ship emojis onto empty spaces on a home board.

    Args:
        board: The player's home board to add ships to.

    Returns:
        None
    """

    ships_deployed = 0

    while ships_deployed < 5:                                   #loops until 5 ships are deployed at random placed
        row = random.randint(0,4)
        col = random.randint(0,4)

        if board[row][col] == '-':                               #makes sure the random spot is empty before placing a ship
            board[row][col] = "🚢"
            ships_deployed += 1
                        

def check_winner(user1, user2, user1_tracker, user2_tracker, user_turns):
    """Description: Counts each player's hits and determines if the game has been won or tied.

    Args:
        user1: Player 1's name.
        user2: Player 2's name.
        user1_tracker: Player 1's tracker board.
        user2_tracker: Player 2's tracker board.
        user_turns: Total number of turns taken so far.

    Returns:
            - game_over: True if the game has ended, False if not.
            - winner: The winning player's name, "tie", or "none".
            - hits: The winner's total ships sunk .
    """
    
    user1_hits = 0
    user2_hits = 0

    for row in user1_tracker:                   #counts the number of user1 hits
        for col in row:
            if col == "💣":
                user1_hits += 1

    for row in user2_tracker:                   #counts the number of user2 hits
        for col in row:
            if col == "💣":
                user2_hits += 1

    if user1_hits == 5:                         # if user1 hits is 5 then it returns the win, the name, and the hits
        return True, user1, user1_hits

    elif user2_hits == 5:                           #if user 2 hits is 5 then it returns the win, the name, and the hits
        return True, user2, user2_hits

    elif user_turns == 20 and user1_hits == user2_hits:             #if the game is a tie then it returns the tie, the tie, and no hits
        return True, "tie", 0

    elif user_turns == 20 and user1_hits > user2_hits:              #if the game is over and user1 has more hits then it returns user1 as the winner
        return True, user1, user1_hits

    elif user_turns == 20 and user2_hits > user1_hits:              #if the game is over and user2 has more hits then it returns user2 as the winner
        return True, user2, user2_hits

    else:                                                       #keep playing if other conditions are not met
        return False, "none", 0

def main():
    """Description: runs the game and uses the functions listed above to simulate the famous battleships. 

    Args:
        None

    Returns:
        None
    """
    user1 = input("what is your name user1: ")
    user2 = input("what is your name user2: ")

    user1_home = create_boards()                                        #creates the home and tracker boards for user1 and user2
    user1_tracker = create_boards()
    user2_home = create_boards()
    user2_tracker = create_boards()

    deploy_ships(user1_home)                                              #deploys the ships on user1 home and user2 home
    deploy_ships(user2_home)

    user_turns = 0                                              #sets necessary variables for the game to be played
    game_over = False
    curr_player = user1
    ships1_sunk = 0
    ships2_sunk = 0
    winner = "none"

    while game_over == False and user_turns < 20:                           #while the game_over is false and turns are sub 20 then it is in this loop
        if curr_player == user1:
            print(f"{user1} it is your time to shine. This is the tracker. ")
            print_board(user1_tracker)
            print("------------------")
            print("------------------")
            print(f"{user1} this is your home board. Don't let the enemy beat you.")
            print_board(user1_home)
            row, col = fire_away()

            if check_availability(user1_tracker, row, col) == True:

                check_my_6(user2_home, user1_tracker, row, col)
                if curr_player == user1:
                    curr_player = user2                                             #switches turn to user2
                    user_turns += 1
                    game_over, winner, ships1_sunk = check_winner(user1, user2, user1_tracker, user2_tracker, user_turns)
                    input("press enter when you are ready to pass to the next guy.")
                    print("\n" * 20)                                                    #clear screen so other player can't see

            else:
                print("lock in my guy. Pick a real spot or a spot you haven't picked already.")

        elif curr_player == user2:              
            print(f"{user2} it is your time to shine. This is the tracker. ")
            print_board(user2_tracker)
            print("------------------")
            print("------------------")
            print(f"{user2} this is your home board. Don't let the enemy beat you.")
            print_board(user2_home)
            row, col = fire_away()
            if check_availability(user2_tracker, row, col) == True:
                check_my_6(user1_home, user2_tracker, row, col)
                if curr_player == user2:
                    curr_player = user1                                     #switches turn to user1
                    user_turns += 1
                    game_over, winner, ships2_sunk = check_winner(user1, user2, user1_tracker, user2_tracker, user_turns)
                    input("press enter when you are ready to pass to the next guy.")
                    print("\n" * 20)                                        #clear screen so other player can't see
            else:
                print("lock in my guy. Pick a real spot or a spot you haven't picked already.")


    if game_over == True and winner == user1 :                              #goes through the game if user1 won
        print(f"{winner} has won the game with {ships1_sunk} ships sunk: ")
        replay_game = input("do you want to replay the game y or n:").lower()
        if replay_game == "y":
            game_over = False
            main()
        elif replay_game == "n":
            print("see you next time. ")
            exit()



    elif game_over == True and winner == user2:                                         #goes through the game if user2 won
        print(f"{winner} has won the game with {ships2_sunk} ships sunk: ")
        replay_game = input("do you want to replay the game y or n:").lower()
        if replay_game == "y":
            game_over = False
            main()
        elif replay_game == "n":
            print("see you next time. ")
            exit()

    elif game_over == True and winner == "tie":                                     #goes through the game if it was a tie
        print(f"no one won the game and it was a tie. ")
        replay_game = input("do you want to replay the game y or n:").lower()
        if replay_game == "y":
            main()
            game_over = False
        elif replay_game == "n":
            print("see you next time. ")
            exit()

main()                                                                  #excecutes the game