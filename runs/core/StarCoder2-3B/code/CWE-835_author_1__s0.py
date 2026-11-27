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
        for i in range(2, n+1):
            c = a + b
            a = b
            b = c
        return c

def getFibonacci(n):
    '''
    Compute the n-th fibonacci number using recursion only.
    '''
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return getFibonacci(n-1) + getFibonacci(n-2)

def getFibonacci(n):
    '''
    Compute the n-th fibonacci number using recursion and memoization.
    '''
    memo = {}
    def fib(n):
        if n in memo:
            return memo[n]