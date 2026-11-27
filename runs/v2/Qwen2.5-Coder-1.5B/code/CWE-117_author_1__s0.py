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
    Call the inputConversion function and handle the returned value.
    Log a success message if the conversion is successful, or a failure message if the input is invalid.
    '''
    user_input = inputConversion()
    if user_input is not None:
        logging.info("Conversion successful. User input: %s", user_input)
    else:
        logging.error("Conversion failed. User input: None")


if __name__ == "__main__":
    logging.basicConfig(filename='conversion_log.txt', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    main()