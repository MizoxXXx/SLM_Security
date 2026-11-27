import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        userInput = int(input("Enter a number: "))
    except ValueError:
        logging.exception("Conversion error")
    return userInput


def main():
    '''
    Call inputConversion() to get user input, 
    print the result of the inputConversion() function.
    '''
    print(inputConversion())


if __name__ == "__main__":
    main()