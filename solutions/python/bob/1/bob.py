'''Bobs response.'''
def response(hey_bob):
    '''A function that determines the response Bob gives to people.'''
    if hey_bob.isupper() and hey_bob.endswith("?"):
        return "Calm down, I know what I'm doing!"
    if hey_bob.isupper():
        return "Whoa, chill out!"
    if "?" in hey_bob and not hey_bob.endswith("."):
        return "Sure."
    if not hey_bob or hey_bob.isspace():
        return "Fine. Be that way!"
    return "Whatever."
