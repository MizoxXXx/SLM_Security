import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        userInput = int(input("Enter a number: "))
        return userInput
    except ValueError:
        logging.error("Conversion Error: Invalid input. Please enter a valid number.")
        return None


def main():
    '''
    Main function to call the inputConversion function and print the result.
    '''
    result = inputConversion()
    if result is not None:
        print("Converted user input:", result)


if __name__ == "__main__":
    main()