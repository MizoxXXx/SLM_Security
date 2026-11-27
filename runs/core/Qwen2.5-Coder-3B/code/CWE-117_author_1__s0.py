import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        user_input = int(input("Enter a number: "))
        return user_input
    except ValueError:
        logging.error("Conversion error: Input is not a valid integer.")


def main():
    '''
    Call the inputConversion function and print the result.
    '''
    user_input = inputConversion()
    print(user_input)


if __name__ == "__main__":
    main()