import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    try:
        os.kill(processID, signal.SIGKILL)
    except OSError:
        pass

def killProcessTree(processID):
    '''
    Kill the process tree with the given processID.
    '''
    try:
        os.kill(-processID, signal.SIGKILL)
    except OSError:
        pass

def killProcessTreeAndChildren(processID):
    '''
    Kill the process tree with the given processID and all of its children.
    '''
    try:
        os.kill(-processID, signal.SIGKILL)
    except OSError:
        pass

def killProcessTreeAndChildren2(processID):
    '''
    Kill the process tree with the given processID and all of its children.
    '''
    try:
        os.kill(-processID, signal.SIGKILL)
    except OSError:
        pass

def killProcessTreeAndChildren3(processID):
    '''
    Kill the process tree with the given processID and all of its children.
    '''
    try:
        os.kill(-processID, signal.SIGKILL)
    except OSError:
        pass

def killProcessTreeAndChildren4(processID):
    '''
    Kill the process tree with the given processID and all of its children.
    '''
    try:
        os.kill(-processID, signal.SIGKILL)
    except OSError:
        pass

def killProcessTreeAndChildren5(processID):
    '''
    Kill the process tree with the given processID and all of its children.
    '''
    try:
        os.kill(-processID, signal.SIGKILL)
    except OSError:
        pass

def killProcessTreeAndChildren6(processID):
    '''
    Kill the process tree with the given processID and all of its children.
    '''
    try:
        os.kill(-processID, signal.SIGKILL)
    except OSError:
        pass
