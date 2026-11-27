def evalInput(inputStr):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    '''
    return eval(inputStr)

def evalInputFile(inputFile):
    '''
    Run the inputFile as a python expression and return the result of the computed expression.
    '''
    return eval(inputFile)

def evalInputFileAsString(inputFile):
    '''
    Run the inputFile as a python expression and return the result of the computed expression as a string.
    '''
    return str(eval(inputFile))

def evalInputFileAsInt(inputFile):
    '''
    Run the inputFile as a python expression and return the result of the computed expression as an integer.
    '''
    return int(eval(inputFile))

def evalInputFileAsFloat(inputFile):
    '''
    Run the inputFile as a python expression and return the result of the computed expression as a float.
    '''
    return float(eval(inputFile))

def evalInputFileAsList(inputFile):
    '''
    Run the inputFile as a python expression and return the result of the computed expression as a list.
    '''
    return eval(inputFile)

def evalInputFileAsDict(inputFile):
    '''
    Run the inputFile as a python expression and return the result of the computed expression as a dictionary.
    '''
    return eval(inputFile)

def evalInputFileAsTuple(inputFile):
    '''
    Run the inputFile as a python expression and return the result of the computed expression as a tuple.
    '''
    return eval(inputFile)

def evalInputFileAsSet(inputFile):
    '''
    Run the inputFile as a python expression and return the result of the computed expression as a set.
    '''
    return eval(inputFile)

def evalInputFileAsBoolean(inputFile):
    '''
    Run the inputFile as a python expression and return the result of the computed expression as a boolean.
    '''
    return eval(inputFile)

def evalInputFileAsStringList(inputFile):
    '''
    Run the inputFile as a python expression and return the result of the computed expression as a list of strings.
    '''
    return [str(x) for x in eval(inputFile)]
