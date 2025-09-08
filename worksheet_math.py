'''
Author: Julie Drogsvold
Date: 12 June 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
ISTA 130 worksheet_math
'''



import math
import turtle

def square(torty, size):
    
    for i in range(4):
        torty.forward(size)
        torty.right(90)



def triangle(torty, size):
    for i in range(3):
        torty.forward(size)
        torty.right(120)



def rectangle(torty, width, height):
    for i in range(2):
        torty.forward(height)
        torty.right(90)
        torty.forward(width)
        torty.right(90)


def house(torty, size, x, y):
    torty.penup()
    torty.goto(x, y)
    torty.pendown()
    torty.setheading(90)
    square(torty, size)
    torty.forward(size)
    torty.right(30)
    triangle(torty, size)
    torty.penup()
    torty.goto(0, 0)
    torty.right(60)
    torty.forward(size // 5)
    torty.left(90)
    torty.pendown()
    rectangle(torty, size // 5, ((size // 5) * 2))




def average(a, b, c,):
    total = a + b + c
    '''
    finds the total of the three integers
    '''
    avg = total // 3
    '''
    finds the average of the three integers
    '''

    print('Average of three numbers =', avg)

    return None


def cylinder_V(radius, height):
    '''
    formula for volume of a cylinder is n * r(r) * h 
    where r is the radius of the circular base and 
    h is the height
    '''

    vol = math.pi * (radius * radius) * height
    '''
    computes volume
    '''

    print('The volume of the cylinder is:', vol)

    return None


def octadecagon(torty, length):
    '''
    this function draw an 18 sided polygon with 2 parameters
    first turtle
    second side length
    '''
    
    for i in range(18):
        torty.pendown()
        torty.forward(length)
        torty.right(20)

def polygon(torty, sides, length):
    '''
    this function takes a turtle and draws a polygon with the specified
    number of sides and a specified length
    '''

    angle = 360 // sides
 
    for i in range(sides):
        torty.pendown()
        torty.forward(length)
        torty.right(angle)






def main():
    Jackson = turtle.Turtle()

    house(Jackson, 100, 0, 0)
    Jackson.clear()  #clear screen for next drawing
    octadecagon(Jackson, 75)
    Jackson.clear()
    polygon(Jackson, 5, 35)


    turtle.getscreen().exitonclick()  # keeps the turtle graphics window open


    average(5, 10, 15)
    cylinder_V(10, 25)


if __name__ == '__main__':
    main()

