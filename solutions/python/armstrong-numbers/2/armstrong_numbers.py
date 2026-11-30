"""Determining whether a number is an Armstrong number or not."""
def is_armstrong_number(number):
    """A function that determines whether a number is an Armstrong number."""
    text = str(number)
    exponent = len(text)
    total_sum = 0
    for extra in text:
        as_number = int(extra)
        total_sum += (as_number ** exponent)
    if total_sum == number:
        return True
    return False
        
