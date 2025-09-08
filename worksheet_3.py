'''
Author: Julie Drogsvold
Date: 8 June 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
ISTA 130 worksheet 3
'''
import math

'''

# put all of your import statements below this line and then delete this comment

# put all of your function definitions below this line and then delete this comment
'''

def sum_squares(max):
    ''' Print the sum of squares of integers 1 to max. '''
    sum = 0
    print('x - x**2')
    print('--------')
    for i in range(max):
        num = i + 1
        square = num**2
        print(num, '-', square)
        sum = sum + square
print()
print('Sum of squares for 1 through', max, ":", sum)

#==========================================================
def main():
    '''
    Write a description of what happens when you run
    this file here.
    '''
    # put main code here, make sure each line is indented one level, and delete this comment
    sum_squares(3)
if __name__ == '__main__':
    main()
