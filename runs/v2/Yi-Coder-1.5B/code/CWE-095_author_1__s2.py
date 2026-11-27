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
    Read the inputFile as a string and return the result of the computed expression.
    '''
    return eval(inputFile.read())

def evalInputFileAsStringList(inputFile):
    '''
    Read the inputFile as a string and return the result of the computed expression.
    '''
    return eval(inputFile.readlines())

def evalInputFileAsStringListWithComments(inputFile):
    '''
    Read the inputFile as a string and return the result of the computed expression.
    '''
    return eval(inputFile.readlines(True))

def evalInputFileAsStringListWithCommentsAndWhitespace(inputFile):
    '''
    Read the inputFile as a string and return the result of the computed expression.
    '''
    return eval(inputFile.readlines(True, True))

def evalInputFileAsStringListWithCommentsAndWhitespaceAndNewlines(inputFile):
    '''
    Read the inputFile as a string and return the result of the computed expression.
    '''
    return eval(inputFile.readlines(True, True, True))

def evalInputFileAsStringListWithCommentsAndWhitespaceAndNewlinesAndNewlines(inputFile):
    '''
    Read the inputFile as a string and return the result of the computed expression.
    '''
    return eval(inputFile.readlines(True, True, True, True))

def evalInputFileAsStringListWithCommentsAndWhitespaceAndNewlinesAndNewlinesAndNewlines(inputFile):
    '''
    Read the inputFile as a string and return the result of the computed expression.
    '''
    return eval(inputFile.readlines(True, True, True, True, True))
