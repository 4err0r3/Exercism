'''Converting a number into its corresponding raindrop sounds.'''
def convert(number):
    '''This function converts  number into its corresponding raindrop sounds.'''
    name = ""
    if number % 3 != 0 and number % 5 != 0 and number % 7 != 0:
        return str(number)
    if number % 3 == 0:
        name += "Pling"
    if number % 5 == 0:
        name += "Plang"
    if number % 7 == 0:
        name += "Plong"
    return name
