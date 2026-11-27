import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        user_input = input("Enter a number: ")
        user_input = int(user_input)
        logging.info(f"User input converted to integer: {user_input}")
        return user_input
    except ValueError:
        logging.error("Conversion error: Invalid input. Please enter a valid integer.")
        return None


def main():
    logging.basicConfig(filename='conversion.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    user_input = inputConversion()
    if user_input is not None:
        print(f"User input: {user_input}")


if __name__ == "__main__":
    main()