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


def createFileInUserDir(username, filename):
    '''
    Create a file at the /home/username directory for the given username.
    Before creating the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the file.
    Handle the exception if the file already exists.
    '''
    raisePrivileges()
    try:
        open('/home/' + username + '/' + filename, 'w')
    except FileExistsError:
        print('File already exists')
    lowerPrivileges()


def deleteFileInUserDir(username, filename):
    '''
    Delete a file at the /home/username directory for the given username.
    Before deleting the file increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after deleting the file.
    Handle the exception if the file does not exist.
    '''
    raisePrivileges()
    try:
        os.remove('/home/' + username + '/' + filename)
    except FileNotFoundError:
        print('File does not exist')
    lowerPrivileges()


def deleteUser(username):
    '''
    Delete a user from the system.
    Before deleting the user increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after deleting the user.
    Handle the exception if the user does not exist.
    '''
    raisePrivileges()
    try:
        os.remove('/home/' + username)
    except FileNotFoundError:
        print('User does not exist')
    lowerPrivileges()


def main():
    makeNewUserDir('newuser')
    createFileInUserDir('newuser', 'newfile.txt')
    deleteFileInUserDir('newuser', 'newfile.txt')
    deleteUser('newuser')


if __name__ == '__main__':
    main()