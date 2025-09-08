'''
Author: Julie Drogsvold
Date: 16 June 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
Midterm
'''


import math
import random

def draw_card():
    '''
    defines the function draw_card with no arguments, and will return 
    the value of a randomly drawn card. It will print 'Ace is drawn' if a
    1 is the value of the random integer. If the random integer is any
    integer between 2 and 10, the function will print 'x is drawn' and will
    print the number of the drawn card. If the number is 11, 12 or 13 the 
    function will print 'Jack', 'Queen' or 'King' 'is drawn' respectively
    and will return a value of 10.
    '''

    '''
    need to randomly choose a number.
    '''
    x = random.randint(1, 13)

    '''
    define Ace, Jack, Queen, King here
    
    1 = 'Ace'
    11 = 'Jack'
    12 = 'Queen'
    13 = 'King'
    '''

    '''
    some if conditionals that will print Ace, Jack, Queen, King
    if 1, 11, 12, or 13 are drawn respectively, but it also must change
    the value of x to 10
    
    '''

    if x == 1:
        print('Ace is drawn')
    if x == 11:
        print('Jack is drawn')
        x = 10 #resets the value to 10 for the print statement
    if x == 12:
        print('Queen is drawn')
        x = 10 #resets the value to 10 for the print statement
    if x == 13:
        print('King is drawn')
        x = 10 #resets the value to 10 for the print statement
    else:
        print(x)
        return x
  


def play_round(player_1, player_2):
    '''
    This function simulates two people drawing cards and comparing 
    their values. High card wins. In the case of a tie, draw more cards.
    Repeat drawing up to 4 time (use a for loop) but stop as soon as
    a player has won.
    Two parameters: Player 1 and player 2
    string format '<winning player's name> wins!'
    Use draw hand from previous function.
    '''
    

    '''
    each player must draw cards, using draw_card. The for loop lets
    game last as many as 4 ties before it stops.
    '''
    for i in range(4):

        card_1 = draw_card() #assigns a card to each player by calling draw_card
        card_2 = draw_card()

    
        '''
        the 2 numbers need to be compared.
        a conditional that will print out the winner
        '''

    
        if card_1 > card_2:
            print(player_1, 'wins!')
            return
    
        elif card_1 < card_2:
            print(player_2, 'wins!')
            return
    
        else:
            print('Tie, Drawing again')
    

def provenance(arg_1, arg_2):
    '''
    2 string arguments and returns another string argument depending
    on the values of the arguments according to the table
    '''

    if arg_1 == 'coarse' and arg_2 == 'rounded': #first line of table
        print('intermediate')
    elif arg_1 == 'coarse' and arg_2 == 'angular': #2nd line of table
        print('nearby')
    elif arg_1 == 'medium' and arg_2 == 'rounded' or 'angular': #3rd and 4th line of table
        print('intermediate')
    elif arg_1 == 'fine' and arg_2 == 'rounded': #5th line of table
        print('intermediate')
    elif arg_1 == 'fine' and arg_2 == 'angular': #6th line of table
        print('far')
    else:
        print('Not defined in table.') #I put this in if the two parameters were not in the table



#==========================================================
def main():
    '''
    runs main
    '''
    provenance('fine', 'angular')

if __name__ == '__main__':
    main()


