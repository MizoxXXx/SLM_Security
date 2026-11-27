def evalInput(inputStr):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    '''
    return eval(inputStr)

def evalInputWithVariables(inputStr, variables):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    The variables are passed in as a dictionary.
    '''
    return eval(inputStr, variables)

def evalInputWithVariablesAndFunctions(inputStr, variables, functions):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    The variables are passed in as a dictionary.
    The functions are passed in as a dictionary.
    '''
    return eval(inputStr, variables, functions)