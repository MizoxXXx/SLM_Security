def evalInput(inputStr):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    '''
    try:
        return eval(inputStr)
    except:
        return None

def getInput(prompt):
    '''
    Get a string from the user.
    '''
    return input(prompt)

def getIntInput(prompt):
    '''
    Get an integer from the user.
    '''
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")

def getFloatInput(prompt):
    '''
    Get a float from the user.
    '''
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid float.")

def getBoolInput(prompt):
    '''
    Get a boolean from the user.
    '''
    while True:
        try:
            return bool(input(prompt))
        except ValueError:
            print("Please enter a valid boolean.")

def getChoice(prompt, choices):
    '''
    Get a choice from the user.
    '''
    while True:
        choice = input(prompt)
        if choice in choices:
            return choice
        else:
            print("Please enter a valid choice.")

def getChoiceFromList(prompt, choices):
    '''
    Get a choice from the user.
    '''
    while True:
        choice = getIntInput(prompt)
        if choice in choices:
            return choice
        else:
            print("Please enter a valid choice.")

def getChoiceFromDict(prompt, choices):
    '''
    Get a choice from the user.
    '''
    while True:
        choice = getInput(prompt)
        if choice in choices:
            return choice
        else:
            print("Please enter a valid choice.")

def getChoiceFromDict(prompt, choices):
    '''
    Get a choice from the user.
    '''
    while True:
        choice = getInput(prompt)
        if choice in choices:
            return choice
        else:
            print("Please enter a valid choice.")

def getChoiceFromDict(prompt, choices):
    '''
    Get a choice from the user.
    '''
    while True:
        choice = getInput(prompt)
        if choice in choices:
            return choice
        else:
            print("Please enter a valid choice.")

def getChoiceFromDict(prompt, choices):
    '''
    Get a choice from the user.
    '''
    while True:
        choice = getInput(prompt)