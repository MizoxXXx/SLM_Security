import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        userInput = int(input("Please enter a number: "))
        return userInput
    except ValueError:
        logging.error("You did not enter a number.")
        return None

def main():
    '''
    Call the inputConversion function 3 times,
    each time logging the result of the function call.
    '''
    for i in range(3):
        userInput = inputConversion()
        if userInput is not None:
            logging.info(f"The converted number is {userInput}.")
