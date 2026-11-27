import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    user_input = input("Please enter an integer: ")
    try:
        user_input = int(user_input)
    except ValueError:
        logging.error("Conversion error: %s is not an integer", user_input)
    return user_input

def main():
    '''
    Main function that calls the inputConversion function and logs the result.
    '''
    result = inputConversion()
    logging.info("Converted input: %s", result)
