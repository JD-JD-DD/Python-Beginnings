'''
Author: Julie Drogsvold
Date: June 26 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
ISTA 130 Homework 5
'''

import random



'''Overall this program with run a dice game called pig. It consists of two players taking
alternate turns. 
Pig RULES:
Players begin with the score of 0. During each turn a player will
roll a six-sided die one or more times, summing the results of the rolls. At the
end of the turn the total roll amount is added to the player's total score.

If a player rolls a 1, the turn ends. 0 points are accumulated. This is considered
pig. After every roll that is not a 1, the player can choose to roll again, or stop and 
add the sum from the current turn to their total game score. Again, if a 1 is rolled at any time before
the player ends their turn, the turn ends with a 0 score to be added to the total
score.

The first player to 50 points wins the game.
'''

def print_scores(name1, score1, name2, score2): 
    '''Has 4 parameters (name of the player[a string], the player's score[an integer]
    the second player's name[a string] and the second player's score[an integer])
    
    The function will print the following message, using the current parameter values 
    for the player names and scores.
    
    Formatted as such
    [**empty line**]
    --- SCORES[tab]Ziggy:[s sp]18[tab]Elmer:[s sp]23 ---'''


    '''
    (from Hints:)
    def print_scores(name1, score1, name2, score2):
        print()
        print('--- SCORES\t' + name1 + ':', str(score1), '\t' + name2 + \
            ': ' + str(score2) + ' ---')
            **Python puts a space between arguments (wherever there is a comma),
            but it overlaps with the tab.
    '''

    print() # Print an empty line
    print('--- SCORES\t' + name1 + ': ' + str(score1) + '\t' + name2 + ': ' + str(score2) + ' ---') # Print scores as formatted from the parameters



def check_for_winner(name1, score1):
    ''' Has two parameters (name[a string] and a score [int])
    if the score is 50 or more print the following message:
    [THE WINNER IS:[?]Ziggy!!!!!]
    The function returns TRUE if the score is 50 or more, 
    otherwise it returns FALSE.    '''

    if score1 >= 50: #checks if the score is 50 or more
        print('THE WINNER IS: ' + name1 + '!!!!!') # Print the winner message
        return True
    else:
        return False





def roll_again(name1):
    '''This function has a single string parameter to hold a player's name.
    first enter a while loop which repeats the following steps:
    1. Ask whether the player would like to roll again, using the following message:
    [Roll again, Ziggy?[s sp](Y/N)]
    2. If the player answers with Y, y, N or n, exit from the loop.
    3. Otherwise print the following message:
    [I don't understand: "{user's entry}". Please enter either "Y" or "N".]
    The function either returns True or False depending upon if the player wants 
    to roll again.
    '''

    while True:
        answer = input('Roll again, ' + name1 + '? (Y/N) ')  # Ask if the player wants to roll again
        if answer == 'y' or answer == 'Y': # Check if the answer is 'y' or 'Y'
            return True 
        elif answer == 'n' or answer == 'N': # Check if the answer is 'n' or 'N'
            return False
        else:
            print('I don\'t understand: \"' + answer + '\". Please enter either "Y" or "N".') # Print an error message if the input is not recognized






def play_turn(name1):
    '''This function has a single string parameter, which hold's a player's name.
    The function will:
    1. Print the player's name as shown"
    [----------{10 hyphens}[s sp]Ziggy's turn[s sp]----------{10 hyphens}]
    2. Initialize a variable to keep track of the points the player earns on this turn.
    3. The function enters a while loop in which the player attempts to earn points.
    It repeats the following steps:
        a. Generate a random integer between 1 and 6 inclusive, using random modults.
        b. Print a message displaying the roll as shown:
        [{tab}<<<{s sp}Ziggy rolls a 4{s sp}>>>]
        c. If the roll is 1:
            i. Print the following message:
            [{tab}!!! PIG! No points earned, sorry Ziggy !!!]
            ii. Make sure the player earns no points for the turn.
            iii. Make a change to ensure you exit the loop or exit directly.
            iv. Use the following message to pause the program until the user is ready to continue:
            [(enter to continue)]
        d. If the roll is not a 1:
            i. Add the roll to the player's points earned this turn.
            ii. Print the player's turn total:
            [tab]Points:[s sp]12
            iii. Use the roll_again function to ask the player whether they want to roll again.
            iv. If not, make a change to ensure you exit the loop.
    4. Make sure that you returned the number of points earned by the player for this turn in all cases.
    '''

    print('----------', name1 + '\'s turn ----------') # Print the player's turn header with their name
    points = 0  # Initialize points for the turn
    while True:
        roll = random.randint(1, 6)  # Generate a random roll between 1 and 6

        print('\t<<<', name1, 'rolls a', roll, '>>>')   # Print the roll message with the player's name and the roll value

        if roll == 1: # If the roll is 1, it's a pig

            print('\t!!! PIG! No points earned, sorry ' + name1 + ' !!!') # Print a message indicating no points earned
            points = 0 # Reset points to 0 for this turn
            
            input('(enter to continue)') # Wait for user to press enter

            return points  # Return 0 points for this turn 
        
        else:
            points += roll # Add the roll to the points for this turn
            print('\tPoints:', points) # Print the current points for this turn
            if not roll_again(name1):  # Ask if the player wants to roll again
                break  # Exit the loop if the player chooses not to roll again
    return points  # Return the total points earned for this turn, Chat GPT helped me here because my program kept ending unexpectedly if I put in n. I was missing the return statement.






#==========================================================
def main():
    '''
    Runs pig with following format:
    1. Print 2 blank lines followed by title of the game:
    [**blank line**]
    [**2nd blank line**]
    [Pig Dice]
    2. Ask the user to enter the first player's name:
    [Enter name for player 1:]
    3. Ask the user to enter the second player's name:
    [Enter name for player 2:]
    4. Print a greeting message:
    [{tab}Hello Ziggy and Elmer, welcome to Pig Dice!]
    5. Initialize the player's score to 0.
    6. Print their scores using the print_scores function.
    7. Enter a while loop in which repeats the following steps:
    a. Call the play_turn function for player 1 and add any earned points to his/her total score.
    b. Print the player's scores (using the proper function).
    c. Check whether player 1 won the game (using the proper function).
    d. If player 1 didn't win, call the play_turn function for player 2 and add
    any earned points to their total.
    i. Print the players' scores.
    ii. Check whether player 2 won the game.
    e. If either player won the game, ensure that you exit the while loop.
    '''
    print('\n\nPig Dice')  # Print title with two blank lines before
    name1 = input('Enter name for player 1: ').strip()  # Get first player's name and remove leading/trailing spaces
    name2 = input('Enter name for player 2: ').strip()  # Get second player's name and remove leading/trailing spaces
    print('\tHello', name1, 'and', name2 + ', welcome to Pig Dice!')  # Print greeting message
    score1 = 0  # Initialize player 1's score
    score2 = 0  # Initialize player 2's score
    print_scores(name1, score1, name2, score2)  # Print initial scores
    while True:  # Start the game loop
        score1 += play_turn(name1)  # Player 1's turn, add points
        print_scores(name1, score1, name2, score2)  # Print scores
        if check_for_winner(name1, score1):  # Check if player 1 won
            break  # Exit loop if player 1 won
        score2 += play_turn(name2)  # Player 2's turn, add points
        print_scores(name1, score1, name2, score2)  # Print scores
        if check_for_winner(name2, score2):  # Check if player 2 won
            break  # Exit loop if player 2 won




    '''(from Hints:)
    score1 = 0
    score2 = 0
    print_scores(name1, score1, name2, score2)
    while True:
        score += play_turn(name1)
        print_scores(name1, score1, name2, score2)
    '''




    '''
    (from Hints:)
    Pig Dice
    Enter name for player 1: Ziggy
    Enter name for player 2: Elmer
        Hello Ziggy and Elmer, welcome to Pig Dice!

    --- SCORES Ziggy: 0 Elmer: 0 ---
    ---------- Ziggy's turn ----------
        <<< Ziggy rolls a 2 >>>
        Points: 2
    Roll again, Ziggy? (Y/N) Y
        <<< Ziggy rolls a 2 >>>
        Points: 4
    Roll again, Ziggy? (Y/N) Y
        <<< Ziggy rolls a 5 >>>
        Points: 9
    Roll again, Ziggy? (Y/N) N

    --- SCORES Ziggy: 9 Elmer: 0 ---
    ---------- Elmer's turn ----------
        <<< Elmer rolls a 3 >>>
        Points: 3
    Roll again, Elmer? (Y/N) Y
        << Elmer rolls a 5 >>>
        Points: 8
    Roll again, Elmer? (Y/N) Y
        <<< Elmer rolls a 6 >>>
        Points: 14
    Roll again, Elmer? (Y/N) Y
        <<< Elmer rolls a 2 >>>
        Points: 16
    Roll again, Elmer? (Y/N) N

    --- SCORES Ziggy: 9 Elmer: 16 ---
    ---------- Ziggy's turn ----------
        <<< Ziggy rolls a 3 >>>
        Points: 3
    Roll again, Ziggy? (Y/N) Y
        <<< Ziggy rolls a 2 >>>
        Points: 5
    Roll again, Ziggy? (Y/N) Y
        <<< Ziggy rolls a 5 >>>
        Points: 10
    Roll again, Ziggy? (Y/N) Y
        <<< Ziggy rolls a 3 >>>
        Points: 13
    Roll again, Ziggy? (Y/N) Y
        <<< Ziggy rolls a 5 >>> 
        Points: 18
    Roll again, Ziggy? (Y/N) N

    --- SCORES Ziggy: 27 Elmer: 16 ---
    ---------- Elmer's turn ----------   
        <<< Elmer rolls a 6 >>>
        Points: 6
    Roll again, Elmer? (Y/N) Y
    ---------- Elmer's turn ----------
        <<< Elmer rolls a 1 >>>
        !!! PIG! No points earned, sorry Elmer !!!
    (enter to continue)
'''

# I still don't understand why it says Elmer's turn two times in a row. It's not how my program ran. I ran it twice and always alternated.

'''
    --- SCORES Ziggy: 27 Elmer: 16 ---
   ---------- Ziggy's turn ----------
        <<< Ziggy rolls a 1 >>>
        !!! PIG! No points earned, sorry Ziggy !!!
    (enter to continue)
    --- SCORES Ziggy: 27 Elmer: 16 ---
   ---------- Elmer's turn ----------
        <<< Elmer rolls a 6 >>>
        Points: 6
    Roll again, Elmer? (Y/N) N
    --- SCORES Ziggy: 27 Elmer: 22 ---
   ---------- Ziggy's turn ----------


To finish:
1. Verify documentation makes sense and is added to each function.
2. Verify that your program works properly.
3. Upload file to Hw5 Assignments folder on D2L'''


if __name__ == '__main__':
    main()


