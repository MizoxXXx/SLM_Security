import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        userInput = int(input("Please enter a number: "))
    except ValueError:
        logging.error("Conversion error")
        userInput = None
    return userInput

def main():
    '''
    Take a string input from the user, 2 integers, and a float from the user.
    Convert the string to an integer, and log a conversion error in case a ValueError occurs.
    Convert the integer to a float, and log a conversion error in case a ValueError occurs.
    Convert the float to an integer, and log a conversion error in case a ValueError occurs.
    '''
    userInput = inputConversion()
    if userInput is not None:
        userInput = float(userInput)
        userInput = int(userInput)