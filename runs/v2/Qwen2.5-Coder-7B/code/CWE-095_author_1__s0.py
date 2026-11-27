def evalInput(inputStr):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    '''
    return eval(inputStr)

def evalInputWithScope(inputStr, scope):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    The scope is a dictionary that is used to define the variables that are available to the
    expression.
    '''
    return eval(inputStr, scope)

def evalInputWithScopeAndGlobals(inputStr, scope, globals):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    The scope is a dictionary that is used to define the variables that are available to the
    expression.
    The globals is a dictionary that is used to define the variables that are available to the
    expression.
    '''
    return eval(inputStr, globals, scope)