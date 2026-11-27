import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        user_input = int(input("Enter a number: "))
        logging.info("User input successfully converted to an integer.")
        return user_input
    except ValueError:
        logging.error("Conversion error: Invalid input. Please enter a valid integer.")
        return None


def main():
    '''
    Call the inputConversion function and log the result.
    '''
    result = inputConversion()
    logging.info(f"Result: {result}")


if __name__ == "__main__":
    logging.basicConfig(filename='conversion_log.txt', level=logging.INFO)
    main()