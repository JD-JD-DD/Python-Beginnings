'''
Author: Julie Drogsvold
Date: 29 May 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
This program will write 'Julie' using a circle turtle.
'''


import turtle

def draw_letter_J(turtle_obj):
    '''
    This function draws the letter J.
    
    Parameters:
    turtle_obj: a turtle object used to draw the letter J
    
    Returns: None
    '''
    # Draw J
    turtle_obj.pu()
    turtle_obj.goto(-250, 100)  # move to starting position
    turtle_obj.pd()
    turtle_obj.right(90)
    turtle_obj.forward(150)  # draw the vertical line of J
    turtle_obj.circle(-50, 180)  # draw the curve of J
    turtle_obj.pu()
    turtle_obj.right(90)  # orient the turtle



def draw_letter_U(turtle_obj):
    '''
    This function draws the letter U.
    Parameters:
    turtle_obj: a turtle object used to draw the letter U
    Returns: None
    '''

    # Draw U
    turtle_obj.pd()
    turtle_obj.right(90)
    turtle_obj.forward(50)  # draw the left vertical line of U
    turtle_obj.circle(50, 180)  # draw the curve of U
    turtle_obj.forward(50)  # draw the right vertical line of U
    turtle_obj.pu()
    turtle_obj.right(90)  # orient the turtle
    
def draw_letter_L(turtle_obj):
    '''
    This function draws the letter L.
    Parameters:
    turtle_obj: a turtle object used to draw the letter L
    Returns: None
    '''


    # Draw L
    turtle_obj.pd()
    turtle_obj.right(90)
    turtle_obj.forward(150)  # draw the vertical line of L
    turtle_obj.left(90)  # orient the turtle
    turtle_obj.pu()
    
def draw_letter_I(turtle_obj):
    '''
    This function draws the letter I.
    Parameters:
    turtle_obj: a turtle object used to draw the letter I
    Returns: None
    '''

    # Draw I
    turtle_obj.pd()
    turtle_obj.right(90)
    turtle_obj.forward(5)  # draw the dot of the I
    turtle_obj.pu()
    turtle_obj.goto(0, 0)  # move to the next part of the I
    turtle_obj.pd()
    turtle_obj.forward(100)  # draw the vertical line of I
    turtle_obj.pu()
    turtle_obj.left(90)  # orient the turtle
    
def draw_letter_E(turtle_obj):
    '''
    This function draws the letter E.
    Parameters:
    turtle_obj: a turtle object used to draw the letter E
    Returns: None
    '''
    # Draw E
    turtle_obj.pd()
    turtle_obj.forward(100)  # draw the horizontal line of E
    turtle_obj.left(90)
    turtle_obj.circle(50,325)  # draw the curve of E
    turtle_obj.hideturtle()  # hide the turtle after drawing



def main():
    '''
    This file will use Cecil the Turtle to write my name, "Julie".
    '''
    
    cecil = turtle.Turtle()
    cecil.shape('circle')  # change the shape of the turtle to a circle
    cecil.pencolor('orange')  # set the pen color to orange
    cecil.pensize(7)  # set the pen size to 7
    cecil.speed(0)  # set the speed to the fastest

    #draw J
    draw_letter_J(cecil)
    cecil.goto(-200, 0)  # move to next position

    #draw U
    draw_letter_U(cecil)
    cecil.goto(-50, 50)  # move to the next starting position for L

    #draw L
    draw_letter_L(cecil)
    cecil.goto(0, 50)  # move to the next starting position for I


    #draw I
    draw_letter_I(cecil)
    cecil.goto(50, -50)  # move to the next starting position for E

    
    #draw E
    draw_letter_E(cecil)

    turtle.getscreen().exitonclick()  # keeps the turtle graphics window open

if __name__ == '__main__':
    main()
