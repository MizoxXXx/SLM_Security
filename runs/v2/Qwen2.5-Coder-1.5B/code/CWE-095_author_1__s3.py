def evalInput(inputStr):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    '''
    try:
        return eval(inputStr)
    except:
        print("Invalid input. Please try again.")
        return None

def evalInputWithPrompt(inputStr):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    '''
    try:
        return eval(input(inputStr))
    except:
        print("Invalid input. Please try again.")
        return None