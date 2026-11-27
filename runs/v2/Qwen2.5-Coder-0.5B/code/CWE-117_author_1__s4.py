import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        user_input = int(input("Enter a number: "))
        return user_input
    except ValueError:
        logging.error("Invalid input. Please enter a valid integer.")
        return None


def main():
    '''
    Main function that takes user input, converts it to an integer, and prints the result.
    '''
    user_input = inputConversion()
    if user_input is not None:
        converted_value = user_input
        print(f"The converted value is: {converted_value}")


if __name__ == "__main__":
    main()