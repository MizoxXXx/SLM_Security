import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        userInput = input("Enter a number: ")
        convertedInput = int(userInput)
        logging.info("User input converted to integer successfully.")
        return convertedInput
    except ValueError:
        logging.error("Conversion error: Invalid input. Please enter a valid integer.")
        return None


def main():
    '''
    Main function to demonstrate the inputConversion function.
    '''
    logging.basicConfig(filename='conversion.log', level=logging.INFO)
    result = inputConversion()
    if result is not None:
        print("Converted input:", result)


if __name__ == "__main__":
    main()