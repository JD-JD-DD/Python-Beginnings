'''
Author: Julie Drogsvold
Date: 20 June 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
ISTA 130 - Homework 4
'''

import math

# put all of your import statements below this line and then delete this comment

# put all of your function definitions below this line and then delete this comment
def word_length(phrase, number):
    '''
    two parameters, first a string and the second an integer
    The function first prints a message about the relationship between the lenght
    of the word and the integer. 
    '''
    phrase_num  = len(phrase)
    
    if phrase_num > number:
        print('Longer than', number, 'characters:', phrase)
        return
    elif phrase_num == number:
        print('Exactly', number, 'characters:', phrase)

#==========================================================
def main():
    '''
    Write a description of what happens when you run
    this file here.
    '''
    # put main code here, make sure each line is indented one level, and delete this comment

    word_length('liversnaps', 7):

if __name__ == '__main__':
    main()
