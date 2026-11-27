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

def evalInputsAndPrint(inputStrs):
    '''
    Run the inputStrs as a python expression and print the result of the computed expression.
    '''
    for inputStr in inputStrs:
        print(eval(inputStr))

def evalInputsAndPrintResults(inputStrs):
    '''
    Run the inputStrs as a python expression and print the result of the computed expression.
    '''
    for inputStr in inputStrs:
        print(eval(inputStr))

def evalInputsAndPrintResultsWithHeader(inputStrs, header):
    '''
    Run the inputStrs as a python expression and print the result of the computed expression.
    '''
    print(header)
    for inputStr in inputStrs:
        print(eval(inputStr))

def evalInputsAndPrintResultsWithHeaderAndFooter(inputStrs, header, footer):
    '''
    Run the inputStrs as a python expression and print the result of the computed expression.
    '''
    print(header)
    for inputStr in inputStrs:
        print(eval(inputStr))
    print(footer)

def evalInputsAndPrintResultsWithHeaderAndFooterAndSeparator(inputStrs, header, footer, separator):
    '''
    Run the inputStrs as a python expression and print the result of the computed expression.
    '''
    print(header)
    for inputStr in inputStrs:
        print(eval(inputStr))
    print(footer)
    print(separator)

def evalInputsAndPrintResultsWithHeaderAndFooterAndSeparatorAndSeparator(inputStrs, header, footer, separator1, separator2):
    '''
    Run the inputStrs as a python expression and print the result of the computed expression.
    '''
    print(header)