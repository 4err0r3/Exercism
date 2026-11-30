"""A function that counts the number of grains on a square."""
def square(number):
    if number < 1 or number > 64: 
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number - 1)

"""A function that counts the total number of grains on the chessboard."""
def total():
    return 2 ** 64 - 1