#!/usr/bin/python3
import sys


def factorial(n):
    """
    Function Description:
        Calculate the factorial of a non-negative integer recursively.

    Parameters:
        n (int): The non-negative integer for which to compute the factorial.

    Returns:
        int: The factorial of the given integer n (1 if n is 0).
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


f = factorial(int(sys.argv[1]))
print(f)
