import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        user_input = int(input("Enter an integer: "))
    except ValueError:
        logging.error("Conversion error!")
        user_input = None
    return user_input

def main():
    '''
    Main function to call the inputConversion function.
    '''
    user_input = inputConversion()
    print(f"You entered: {user_input}")
