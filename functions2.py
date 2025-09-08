'''
Author: Julie Drogsvold
Date: 10 June 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
ISTA 130 homework 3 
'''

import math

def print_word(number, word):
    '''
    Exercise 1
    A function called print_word has two parameters. 
        -first parameter is an integer (assume non-negative)
        -second parameter is a string
    The function will print the string (word) on the given number of lines,
    each time preceded by a line number and an arrow.
    '''
    for i in range(1, number + 1):
        '''
        this for loop starts with one and then counts through the first 
        parameter adding 1 each time until it finishes all the iterations
        '''
        print(i, '-->', word)
        ''' 
        this will print each iteration, the text --> and then the second
        parameter
        '''


    return None


def bacteria(minutes, generations):
    '''
    Exercise 2
    A function called bacteria that will print out the number of bacteria
     in a Petri dish as time goes by. The function has two parameters.
        -first parameter is an integer giving the number of minutes it take for a
        a bacterium to split into two new bacteria.
        -second parameter is an integer giving the number of bacterial generations
        to include in the ouptut.
        --Assume you always begin with a single bacterium in the dish and every
        bacterium always splits into two at the end of each time period.
    '''
    bacteria = 1 # start with one bacterium

    for i in range(1, generations + 1):
        '''
        this loop starts with one, and then uses the second parameter to 
        multiply to each iteration to come up with the number of bacteria, and then multiplies 
        bacteria (i) to the the time passed.
        '''
        bacteria *= 2 # every generation the number of bacteria doubles
        time = i * minutes # each iteration multiplies by the time marker indicating time passed
       
        
        print('after', time, 'minutes: ', bacteria, 'bacteria')

    return None

def convert_to_copper(gc, sc, cc):
    '''
    Exercise 3
    A function that has three integer parameters.
        gc represents the number of gold coins
        sc represents the number of silver coins
        cc represents the number of copper coins
    The function will print the numbers of each type of coin followed by the 
    total value of all of the coins when converted to copper.
    Exchange rate
        5 copper pieces (cc) = 1 silver piece (sc)
        10 silver pieces (sc) = 1 gold piece (gc)
    '''
    copper_gold = ((gc * 10) * 5) # gold to copper
    copper_silver = (sc * 5) # silver to copper
    copper_copper = cc # amount of copper
    '''
    above assignments convert each type of coin into copper amounts
    '''

    total = copper_gold + copper_silver + copper_copper
    '''
    sums all the conversions into a total for the end of the print
    '''

    print(gc, 'gp,', sc, 'sp,', cc, 'cp converted to copper is:', total, 'cp')
    '''
    I realize I made it harder on myself perhaps not using the variables gp, sp and cp
    but I wanted to keep what I was 'printing' and my variables separate
    '''

    return None


def convert_from_copper(copper):
    '''
    Exercise 4
    A function that takes an amount of copper coins and converts them into their
    the fewest number of coins, which means the most gold, silver and remaining copper
    per the same conversion as in 'convert_to_copper'
        5 copper pieces (cc) = 1 silver piece (sc)
        10 silver pieces (sc) = 1 gold piece (gc)
    '''
    gold = copper // 50
    rem = copper % 50
    silver = rem // 5
    cop_rem = rem % 5
    

    '''
    this converts the copper into possible number of gold pieces. The remainder
    is how many copper coins you will have remaining from that conversion 'rem'. 
    Then it converts the silver pieces from the copper remainder 'rem'.
    finally it identifies how many copper pieces there are 'cop_rem' left over.
    '''

    print(copper, 'copper pieces is:', gold, 'gp,', silver, 'sp,', cop_rem, 'cp')


    return None


def repeat_word(word, row, column):
    '''
    Exercise 5
    This function has three parameters.
    The first is for a word (a string). 
    The second is for an integer representing a number of rows.
    The third is for an integer representing a number of columns. 
    
    The function prints the word in a number of rows equal to the 
    value of the rows parameter and each row contains the word
    repeated a number of times equal to the columns parameter.
    '''
    

    for i in range(row):
        '''
        a for loop with the number of rows to print
        '''
        print(word * column) 
        '''
        since the print is within the loop, this repeats the word for 
        the number of columns
        '''

    return None


def text_triangle(row):
    '''
    Exercise 6
    Using what was done in Exercise 5, this function will take an
    integer parameter and create a triangle of text with an 'X'.
    '''

    for i in range(row - 1): #for loop, number of rows to print

        print('X' * (i + 1))
    print('X' * row)

    '''
    I read the extra verbage for this exercise after the output guide,
    and I admit, it made it a lot more confusing. I wrote the above 
    and to me it prints correctly, but now I'm not sure. Why does that 
    pseudocode have two print lines?'''
    '''
    OK, so even though when I tested it in Python through main it worked, 
    it does not pass the test_function written the way I have it now, below:
    
    for i in range(row): #for loop, number of rows to print

        this creates the current number of rows

        print('X' * (i + 1))
    
        this starts the print with 1 X and adds another X in each iteration.
    That is frustrating. 
    '''


    return None



def surface_area_of_cylinder(radius, height):
    '''
    Exercise 7
    This function that takes two arguments. 
        The first is a float representing the radius of a cylinder. 
        The second is a float representing the height of a cylinder. 
    The function calculates and prints the surface area of a cylinder 
    with the given radius and height. You will need to import the 
    math module and use the math.pi constant. 
    The formula is: SA = 2πr2 + 2πrh
    '''
    surface_area = (2 * math.pi * (radius * radius)) + (2 * math.pi * radius * height)
    '''
    This calculates the surface area as written in the given formula
    '''

    print('The surface area of a cylinder with radius', radius, 'and height', height, 'is', surface_area)
    return None


def tree_height(distance_a, distance_c):
    '''
    Exercise 8
        square root is calculated by math.sqrt(parameter)
        Pythagorean Theorem is a2 + b2 = c2  (squared, not *2)
            a = distance from you to the tree
            b = the unknown height of the tree
            c = the length of the kite string
    This function has two parameters. It will calculate and print 
    the height of the tree, or 'b' in the Theorem
        First parameter is the distance from you to the tree or 'a'
        Second parameter is the distance of the string from you to the kite or 'c'
    '''
    
    c = distance_c * distance_c
    a = distance_a * distance_a
    b_square = c - a
    b = math.sqrt(b_square)
    '''
    solves for b
    '''

    print('Kite string:', distance_c)
    print('Distance:', distance_a)
    print('Height:', b)

    return None



















def main():

    print_word(4, 'mississippi')

    bacteria(21, 3)

    convert_to_copper(15, 23, 12)

    convert_from_copper(3242)

    repeat_word('Kobold', 5, 3)

    text_triangle(10)
    
    surface_area_of_cylinder(0.0, 1.0)

    tree_height(100, 141.421356)


    
if __name__ == '__main__':
    main()    

