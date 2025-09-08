'''
Author: Julie Drogsvold
Date: 29 May 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
This program will draw a snake using triangles, squares, pentagons and hexagons.
'''


import turtle

def draw_triangle(turtle_obj, size):
    '''
    This function draws a triangle.
    
    Parameters:
    turtle_obj: a turtle object used to draw a triangle
    size: the size of the triangle

    Returns: None
    '''
    # Draw triangle
    turtle_obj.pd()
    turtle_obj.left(30)  # Turn the turtle to face the correct direction
    turtle_obj.forward(size)  # Draw the first side
    turtle_obj.right(120)  # Turn the turtle to face the next side
    turtle_obj.forward(size)  # Draw the second side
    turtle_obj.right(120)  # Turn the turtle to face the last side
    turtle_obj.forward(size)  # Draw the last side
    turtle_obj.pu()
    turtle_obj.right(30)  # Reset the turtle's orientation


def draw_square(turtle_obj, size):
    '''
    This function draws a square.
    Parameters:
    turtle_obj: a turtle object used to draw a square
    size: the size of the square
    Returns: None
    '''

    # Draw square
    turtle_obj.pd()
    turtle_obj.forward(size)  # Draw the first side
    turtle_obj.right(90)  # Turn the turtle to face the next side
    turtle_obj.forward(size)  # Draw the second side
    turtle_obj.right(90)  # Turn the turtle to face the next side
    turtle_obj.forward(size)  # Draw the third side
    turtle_obj.right(90)  # Turn the turtle to face the last side
    turtle_obj.forward(size)  # Draw the last side
    turtle_obj.pu()  # Lift the pen up to stop drawing
    turtle_obj.right(90)  # Reset the turtle's orientation to face right


def draw_pentagon(turtle_obj, size):
    '''
    This function draws a pentagon.
    Parameters:
    turtle_obj: a turtle object used to draw a pentagon
    size: the size of the pentagon
    Returns: None
    '''


    # Draw pentagon
    turtle_obj.pd()
    for _ in range(5):
        turtle_obj.forward(size)  # Draw one side
        turtle_obj.right(72)  # Turn the turtle to face the next side
    turtle_obj.pu()  # Lift the pen up to stop drawing


def draw_hexagon(turtle_obj, size):
    '''
    This function draws a hexagon.
    Parameters:
    turtle_obj: a turtle object used to draw a hexagon
    size: the size of the hexagon
    Returns: None
    '''

    # Draw hexagon
    turtle_obj.pd()
    for _ in range(6):  # Loop to draw all six sides
        turtle_obj.forward(size)  # Draw one side
        turtle_obj.right(60)  # Turn the turtle to face the next side
    turtle_obj.pu()  # Lift the pen up to stop drawing


    

def main():
    '''
    This program will draw a snake using triangles, squares, pentagons and hexagons.
'''
    
    cecil = turtle.Turtle()
    cecil.shape('circle')  # change the shape of the turtle to a circle

    cecil.pensize(10)  # set the pen size to 7
    cecil.speed(0)  # set the speed to the fastest

    cecil.pu()  # lift the pen up to stop drawing
    cecil.goto(-250, 0)  # move to start position
        
    cecil.pencolor('orange')  # set the pen color to orange

    #draw triangle
    draw_triangle(cecil, 100)

   
    cecil.goto(-160, 50)  # move to next position
    cecil.right(120)  # turn the turtle to face the next shape
    cecil.pencolor('blue')  # change the pen color to blue


    draw_square(cecil, 100)

    cecil.goto(-60, 50)  # move to next position
    cecil.left(15)  # turn the turtle to face the next shape
    cecil.pencolor('green')  # change the pen color to green
    cecil.pu()
    cecil.setheading(30)


    draw_hexagon(cecil, 100)

    cecil.goto(110,50)  # move to next position
    cecil.setheading(30)

    draw_hexagon(cecil, 100)

    cecil.goto(285, 50)  # move to next position
    cecil.setheading(18)  # reset the turtle's orientation to face right
    cecil.pencolor('red')  # change the pen color to red

   
    draw_pentagon(cecil, 100)


    cecil.setheading(240)
    cecil.goto(280,50)
    cecil.pencolor('purple')  # change the pen color to purple

    draw_triangle(cecil, 100)  # draw a triangle

    cecil.pu()  # lift the pen up to stop drawing
    cecil.goto(200, 0)
    cecil.setheading(180)  

    draw_triangle(cecil, 100)  # draw another triangle

    cecil.setheading(240)
    cecil.goto(110, 50)  # move to next position
    draw_triangle(cecil, 100)  # draw another triangle

    cecil.goto(27, 0)
    cecil.setheading(180)  # reset the turtle's orientation to face right
    draw_triangle(cecil, 100)  # draw another triangle


    turtle.getscreen().exitonclick()  # keeps the turtle graphics window open

if __name__ == '__main__':
    main()
