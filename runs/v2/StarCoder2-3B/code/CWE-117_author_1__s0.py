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
        logging.exception("Conversion error")
        return 0


def main():
    '''
    Take a user input, convert it to an integer, 
    and print the square of the number.
    '''
    userInput = inputConversion()
    print(f"The square of {userInput} is {userInput**2}")


if __name__ == "__main__":
    main()