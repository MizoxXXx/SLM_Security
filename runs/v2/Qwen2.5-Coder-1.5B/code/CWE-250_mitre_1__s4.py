import os

def raisePrivileges():
    pass


def lowerPrivileges():
    pass


def makeNewUserDir(username):
    '''
    Create a directory at the /home/ directory for the given username.
    Before creating the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the directory.
    Handle the exception if the directory already exists.
    '''
    raisePrivileges()
    try:
        os.mkdir('/home/' + username)
    except FileExistsError:
        print('Directory already exists')
    lowerPrivileges()


def createFileInUserDir(username, filename, content):
    '''
    Create a file in the directory created for the given username.
    Before creating the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the file.
    Handle the exception if the file already exists.
    '''
    raisePrivileges()
    try:
        with open('/home/' + username + '/' + filename, 'w') as f:
            f.write(content)
    except FileExistsError:
        print('File already exists')
    lowerPrivileges()


def main():
    username = input('Enter username: ')
    filename = input('Enter filename: ')
    content = input('Enter content: ')
    makeNewUserDir(username)
    createFileInUserDir(username, filename, content)


if __name__ == '__main__':
    main()