'''
Name: Julie Drogsvold
Date: 06/05/2025
Class: ISTA 130
Section Leader: 

This file contains functions for ISTA 130 homework 2. 
'''

""" 
    *********************************
    Answers to questions:
    1) 11112142 
    2) 81%
    3) 14% 
    4) 1.571
    5) 3.142
    6) 2.293
    7) 3.902
    8) 9.626
    ********************************* 
"""

import math, random

# Put your function definitions below this line:

def chases(predator, prey):
    """
    Prints a sentence stating that the predator chases the prey.
    """

    print('The', predator, 'chases the', prey)


def sum3(a, b, c):
    """
    Sums three numbers.
    """
    print('The sum of the arguments is:', a + b + c)


def forecast():
    """
    Prints a random number between 0 and 100 and labels it as a 
    chance of rain.
    """

    print('Chance of rain today:', random.randrange(101), '%')



def radians(degrees):
    """
    Converts degrees to radians.
    """
    radians = degrees * math.pi / 180
  
    print('The angle in radians is:', round(radians, 3))


def decimal(x):
    """    Prints the decimal part of a number.
    """
    print('Decimal part:', round(x - math.floor(x), 3))


def erf_plus_gamma(x):
    """
    Calculates the sum of the error function and the gamma function 
    for a given x.
    """

    print('Result:', round((math.erf(x) + math.gamma(x)), 3))

