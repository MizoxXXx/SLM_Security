import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        userInput = int(input("Please enter an integer: "))
    except ValueError:
        logging.error("You did not enter an integer.")
        userInput = inputConversion()
    return userInput

def main():
    '''
    Take a string input from the user, 10 times.
    Convert the input to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Print the converted user input.
    '''
    for i in range(10):
        userInput = inputConversion()
        print(f"You entered: {userInput}")
