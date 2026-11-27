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


def makeNewUser(username, password):
    '''
    Create a user with the given username and password.
    Before creating the user increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the user.
    Handle the exception if the user already exists.
    '''
    raisePrivileges()
    try:
        os.system('useradd -p ' + password + ' ' + username)
    except FileExistsError:
        print('User already exists')
    lowerPrivileges()


def main():
    makeNewUserDir('newuser')
    makeNewUser('newuser', 'newuser')


if __name__ == '__main__':
    main()