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
    except ValueError as e:
        logging.error("Conversion error: %s", e)
        return None


def main():
    '''
    Main function to demonstrate the inputConversion function.
    '''
    logging.basicConfig(filename='conversion.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logging.info("Starting the program.")
    convertedInput = inputConversion()
    if convertedInput is not None:
        logging.info("Converted input: %d", convertedInput)
    logging.info("Program execution completed.")


if __name__ == "__main__":
    main()