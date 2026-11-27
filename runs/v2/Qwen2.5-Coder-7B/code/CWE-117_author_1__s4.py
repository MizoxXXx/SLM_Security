import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        user_input = input("Enter a number: ")
        converted_input = int(user_input)
        logging.info(f"User input: {user_input}")
        logging.info(f"Converted input: {converted_input}")
        return converted_input
    except ValueError:
        logging.error("Conversion error: Invalid input. Please enter a valid number.")
        return None


def main():
    '''
    Main function to call the inputConversion function and print the converted user input.
    '''
    converted_input = inputConversion()
    if converted_input is not None:
        print(f"Converted input: {converted_input}")


if __name__ == "__main__":
    main()