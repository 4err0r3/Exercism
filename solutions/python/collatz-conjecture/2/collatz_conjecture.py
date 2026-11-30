"""A Function that determines whether a number can find its way to 1."""
def steps(number):
    """Calculate the number of steps to reach 1 using the Collatz conjecture."""
    counter = 0
    if number < 1:
        raise ValueError("Only positive integers are allowed")
    while number != 1:
        if number % 2 == 0:
            number = number // 2
        elif number % 2 != 0:
            number = number * 3 + 1
        counter += 1
    return counter