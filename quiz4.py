'''
Author: Julie Drogsvold
Date: 10 June 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
ISTA 130 homework 3 
'''

import math

def double_str(word, n):
    '''
    write a function that doubles the letters in a string argument.
    i.e. 'dog' = 'ddoogg'
    Use two parameters, a string and a number, to identify the word
    and how many times you want the letters repeated.
    the function uses a for loop
    '''
    new_string = ''

    '''the expression creates a space for our return to start'''

    for i in range(len(word)):
        '''for loop says that we will be looking at the characters in the string'''
        new_string += word[i] *n
        '''new word will go through each character and repeat each letter 
        by the number of times in parameter n'''
    return new_string
''' result of the function'''






def main():
    character_total = double_str('dog',2)
    '''calling the function using these parameters and storing it into 
    character_total'''
    print(character_total)
    '''prints the result of the function'''

    
if __name__ == '__main__':
    main()    








