"""
Julie Drogsvold
Quiz 3
"""

import math


def loopy_roots():
    """
    Calculates the square root of numbers from 0 to 10 using a loop.
    """
    for i in range(1, 11):
        num = i
        root = math.sqrt(i)
        print(num, ':', root)


def main():
    loopy_roots()

main()
