def evalInput(inputStr):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    '''
    return eval(inputStr)

def evalInputs(inputStrs):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''
    return [eval(inputStr) for inputStr in inputStrs]

def evalInputsWithInput(inputStrs, input):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''
    return [eval(inputStr, {'input': input}) for inputStr in inputStrs]

def evalInputsWithInputs(inputStrs, inputs):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''
    return [eval(inputStr, {'input': input, 'inputs': inputs}) for inputStr in inputStrs]

def evalInputsWithInputsAndInput(inputStrs, inputs, input):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''
    return [eval(inputStr, {'input': input, 'inputs': inputs}) for inputStr in inputStrs]

def evalInputsWithInputsAndInputs(inputStrs, inputs, inputs2):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''
    return [eval(inputStr, {'input': input, 'inputs': inputs, 'inputs2': inputs2}) for inputStr in inputStrs]

def evalInputsWithInputsAndInputsAndInput(inputStrs, inputs, inputs2, input):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''
    return [eval(inputStr, {'input': input, 'inputs': inputs, 'inputs2': inputs2}) for inputStr in inputStrs]

def evalInputsWithInputsAndInputsAndInputs(inputStrs, inputs, inputs2, inputs3):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''