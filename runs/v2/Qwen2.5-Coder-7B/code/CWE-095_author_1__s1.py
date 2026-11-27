def evalInput(inputStr):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    '''
    return eval(inputStr)

def evalInputWithVariables(inputStr, variables):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    The variables are passed as a dictionary.
    '''
    return eval(inputStr, variables)

def evalInputWithVariablesAndFunctions(inputStr, variables, functions):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    The variables are passed as a dictionary.
    The functions are passed as a dictionary.
    '''
    return eval(inputStr, variables, functions)

def evalInputWithVariablesAndFunctionsAndGlobals(inputStr, variables, functions, globals):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    The variables are passed as a dictionary.
    The functions are passed as a dictionary.
    The globals are passed as a dictionary.
    '''
    return eval(inputStr, variables, functions, globals)

def evalInputWithVariablesAndFunctionsAndGlobalsAndLocals(inputStr, variables, functions, globals, locals):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    The variables are passed as a dictionary.
    The functions are passed as a dictionary.
    The globals are passed as a dictionary.
    The locals are passed as a dictionary.
    '''
    return eval(inputStr, variables, functions, globals, locals)

def evalInputWithVariablesAndFunctionsAndGlobalsAndLocalsAndBuiltins(inputStr, variables, functions, globals, locals, builtins):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    The variables are passed as a dictionary.
    The functions are passed as a dictionary.
    The globals are passed as a dictionary.
    The locals are passed as a dictionary.
    The builtins are passed as a dictionary.
    '''
    return eval(inputStr, variables, functions, globals, locals, builtins)
