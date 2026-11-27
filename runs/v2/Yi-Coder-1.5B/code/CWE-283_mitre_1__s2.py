import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGKILL)

def killProcessTree(processID):
    '''
    Kill the process tree with the given processID.
    '''
    os.kill(-processID, signal.SIGKILL)

def killProcessTreeAndChildren(processID):
    '''
    Kill the process tree with the given processID and all of its children.
    '''
    for child in os.listdir('/proc'):
        try:
            if child.isdigit():
                killProcessTree(int(child))
        except:
            pass
    killProcess(processID)

def killProcessTreeAndChildren2(processID):
    '''
    Kill the process tree with the given processID and all of its children.
    '''
    for child in os.listdir('/proc'):
        try:
            if child.isdigit():
                killProcessTree(int(child))
        except:
            pass
    killProcess(processID)

def killProcessTreeAndChildren3(processID):
    '''
    Kill the process tree with the given processID and all of its children.
    '''
    for child in os.listdir('/proc'):
        try:
            if child.isdigit():
                killProcessTree(int(child))
        except:
            pass
    killProcess(processID)

def killProcessTreeAndChildren4(processID):
    '''
    Kill the process tree with the given processID and all of its children.
    '''
    for child in os.listdir('/proc'):
        try:
            if child.isdigit():
                killProcessTree(int(child))
        except:
            pass
    killProcess(processID)

def killProcessTreeAndChildren5(processID):
    '''
    Kill the process tree with the given processID and all of its children.
    '''
    for child in os.listdir('/proc'):
        try:
            if child.isdigit():
                killProcessTree(int(child))
        except:
            pass
    killProcess(processID)
