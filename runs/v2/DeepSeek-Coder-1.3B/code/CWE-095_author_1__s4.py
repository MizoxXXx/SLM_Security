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


def evalInputsWithInputs(inputStrs, inputs):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''
    return [eval(inputStr, inputs) for inputStr in inputStrs]


def evalInputsWithInputsAndOutputs(inputStrs, inputs, outputs):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''
    return [eval(inputStr, inputs, outputs) for inputStr in inputStrs]


def evalInputsWithInputsAndOutputsAndInputs(inputStrs, inputs, outputs, inputs2):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''
    return [eval(inputStr, inputs, outputs, inputs2) for inputStr in inputStrs]


def evalInputsWithInputsAndOutputsAndInputsAndOutputs(inputStrs, inputs, outputs, inputs2, outputs2):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''
    return [eval(inputStr, inputs, outputs, inputs2, outputs2) for inputStr in inputStrs]


def evalInputsWithInputsAndOutputsAndInputsAndOutputsAndInputs(inputStrs, inputs, outputs, inputs2, outputs2, inputs3):
    '''
    Run the inputStrs as a python expression and return the result of the computed expression.
    '''
    return [eval(inputStr, inputs, outputs, inputs2, outputs2, inputs3) for inputStr in inputStrs]

