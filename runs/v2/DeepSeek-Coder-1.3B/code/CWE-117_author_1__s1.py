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
        logging.error("Invalid input. Please enter a valid integer.")
        userInput = inputConversion()
    return userInput


def main():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    userInput = inputConversion()
    print(userInput)


if __name__ == "__main__":
    main()