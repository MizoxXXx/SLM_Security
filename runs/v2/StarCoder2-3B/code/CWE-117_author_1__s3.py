import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    try:
        userInput = int(input("Please enter an integer: "))
        return userInput
    except ValueError:
        logging.exception("Conversion error")
        return None

def main():
    '''
    Call inputConversion() to get user input, 
    check if the input is valid, 
    and if so, print the user input.
    '''
    userInput = inputConversion()
    if userInput is not None:
        print(userInput)

if __name__ == "__main__":
    main()/README.md
# Python-Projects
