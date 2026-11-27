def getFibonacci(n):
    '''
    Compute the n-th fibonacci number using loops only.
    '''
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        a = 0
        b = 1
        for i in range(2, n + 1):
            c = a + b
            a = b
            b = c
        return b

def getFibonacciRecursive(n):
    '''
    Compute the n-th fibonacci number using recursion only.
    '''
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return getFibonacciRecursive(n - 1) + getFibonacciRecursive(n - 2)

def getFibonacciRecursiveMemo(n, memo = {}):
    '''
    Compute the n-th fibonacci number using recursion only.
    '''
    if n == 0:
        return 0