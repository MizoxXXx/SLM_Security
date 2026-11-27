import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    while True:
        try:
            userInput = int(input("Please enter a number: "))
            logging.info("User input: %s", userInput)
            break
        except ValueError:
            logging.error("Conversion error: %s", userInput)
            print("Please enter a valid number.")
    return userInput


def main():
    '''
    Call the inputConversion() function and store the returned value in a variable.
    Print the variable.
    '''
    userInput = inputConversion()
    print(userInput)


if __name__ == "__main__":
    main()