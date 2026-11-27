import logging


def inputConversion():
    '''
    Take a string input from the user, 
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    Return the converted user input.
    '''
    while True:
        try:
            userInput = int(input("Enter an integer: "))
            return userInput
        except ValueError:
            logging.error("Invalid input. Please enter an integer.")

def main():
    '''
    Take a string input from the user, 10 times,
    convert it to an integer within try-except block and log a conversion error in case a ValueError occurs.
    '''
    for i in range(10):
        try:
            userInput = inputConversion()
            print(f"You entered: {userInput}")
        except ValueError:
            print("Invalid input. Please enter an integer.")
