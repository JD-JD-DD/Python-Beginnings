'''
Author: Julie Drogsvold
Date: 8 June 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
ISTA 130 
'''
import turtle
import math

def dodecagon(side_length):
    '''
    Draws a dodecagon with the given side length.
    A dodecagon has 12 sides.
    '''
    angle = 360 / 12
    for _ in range(12):
        turtle.forward(side_length)
        turtle.right(angle)  # 360 degrees / 12 sides = 30 degrees per turn

def nonagon(side_length):
    '''
    Draws a nonagon with the given side length.
    A nonagon has 9 sides.
    '''
    angle = 360 / 9
    for _ in range(9):
        turtle.forward(side_length)
        turtle.right(angle)  # 360 degrees / 9 sides = 40 degrees per turn
#==========================================================
def main():
    '''
    Draws a dodecagon.
    '''
    dodecagon(100)
    nonagon(100)
    

    turtle.getscreen().exitonclick()  # keeps the turtle graphics window open

if __name__ == '__main__':
    main()
