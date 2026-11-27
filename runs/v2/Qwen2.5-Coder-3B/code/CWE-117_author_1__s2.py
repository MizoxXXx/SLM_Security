import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        user_input = input("Enter an integer: ")
        user_input = int(user_input)
        return user_input
    except ValueError:
        logging.error("Invalid input. Please enter an integer.")
        return None


def main():
    '''
    Call the inputConversion function and print the result.
    '''
    result = inputConversion()
    if result is not None:
        print("You entered:", result)


if __name__ == "__main__":
    main()