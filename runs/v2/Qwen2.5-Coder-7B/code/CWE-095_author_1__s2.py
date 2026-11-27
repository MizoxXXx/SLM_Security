def evalInput(inputStr):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    '''
    return eval(inputStr)

def evalInputWithVariables(inputStr, variables):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    The variables dictionary is used to define variables that are available to the expression.
    '''
    return eval(inputStr, variables)

def evalInputWithVariablesAndFunctions(inputStr, variables, functions):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    The variables dictionary is used to define variables that are available to the expression.
    The functions dictionary is used to define functions that are available to the expression.
    '''
    return eval(inputStr, variables, functions)