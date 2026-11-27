import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        user_input = int(input("Enter a number: "))
        logging.info("User input converted to an integer: %s", user_input)
        return user_input
    except ValueError:
        logging.error("Invalid input. Please enter a valid integer.")
        return None


def main():
    '''
    Main function to demonstrate the usage of inputConversion function.
    '''
    user_input = inputConversion()
    if user_input is not None:
        print("User input:", user_input)


if __name__ == "__main__":
    main()