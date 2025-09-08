'''
Author: Julie Drogsvold
Date: 31 May 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
A function to draw a rectangle using the turtle graphics library, 
using three parameters. The first parameter is the turtle object,
the second is the width of the rectangle, and the third is the height.
'''


import turtle

def rectangle(turtle_obj, width, height):
    ''' 
    Draws a rectangle with the specified width and height.
    
    Parameters:
        turtle_obj: turtle object
        width: int, the width of the rectangle
        height: int, the height of the rectangle
    
    Returns:
        None
    '''
    
    # Draw the rectangle
    for _ in range(2):
        turtle_obj.forward(width)
        turtle_obj.left(90)
        turtle_obj.forward(height)
        turtle_obj.left(90)
    
    # End function
    return None

#==========================================================
def main():
    '''
    A function to draw a rectangle using the turtle graphics library, 
    using three parameters. The first parameter is the turtle object,
    the second is the width of the rectangle, and the third is the height.
    '''
    
    my_turtle = turtle.Turtle()
 
    my_turtle.shape('turtle') # Set the shape of the turtle to a turtle
    my_turtle.pensize(10) # Set the pen size to 10
    my_turtle.speed(0) # Set the speed of the turtle to 0 (fastest)
    my_turtle.pencolor('red') # Set the pen color to red

    rectangle(my_turtle, 100, 50) # Call the rectangle function with width 100 and height 50


    turtle.getscreen().exitonclick()  # keeps the turtle graphics window open

if __name__ == '__main__':
    main()
