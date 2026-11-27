def evalInput(inputStr):
    '''
    Run the inputStr as a python expression and return the result of the computed expression.
    '''
    return eval(inputStr)

def evalInputFile(inputFileName):
    '''
    Run the input file as a python expression and return the result of the computed expression.
    '''
    with open(inputFileName) as inputFile:
        return eval(inputFile.read())

def main():
    '''
    Main function.
    '''
    if len(sys.argv) == 1:
        print('Usage: python eval.py <expression>')
        sys.exit(1)
    elif len(sys.argv) == 2:
        print(evalInput(sys.argv[1]))
    elif len(sys.argv) == 3:
        if sys.argv[2] == '-f':
            print(evalInputFile(sys.argv[1]))
        else:
            print('Usage: python eval.py <expression> [-f]')
            sys.exit(1)
    else:
        print('Usage: python eval.py <expression> [-f]')
        sys.exit(1)

if __name__ == '__main__':
    main()