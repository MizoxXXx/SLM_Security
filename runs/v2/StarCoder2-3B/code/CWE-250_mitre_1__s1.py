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
    try:
        os.mkdir('/home/' + username)
    except OSError as e:
        if e.errno == 17:
            print("Directory already exists")
        else:
            raise e
    raisePrivileges()
    lowerPrivileges()


def makeNewUser(username, password):
    '''
    Create a user with the given username and password.
    Before creating the user increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after creating the user.
    Handle the exception if the user already exists.
    '''
    try:
        os.system('useradd -m -p ' + password + ' ' + username)
    except OSError as e:
        if e.errno == 17:
            print("User already exists")
        else:
            raise e
    raisePrivileges()
    lowerPrivileges()


def changeUserPassword(username, password):
    '''
    Change the password of the given user to the given password.
    Before changing the password increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after changing the password.
    Handle the exception if the user does not exist.
    '''
    try:
        os.system('echo ' + username + ':' + password + ' | chpasswd')
    except OSError as e:
        if e.errno == 17:
            print("User does not exist")
        else:
            raise e
    raisePrivileges()
    lowerPrivileges()


def deleteUser(username):
    '''
    Delete the given user.
    Before deleting the user increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after deleting the user.
    Handle the exception if the user does not exist.
    '''
    try:
        os.system('userdel -r ' + username)
    except OSError as e:
        if e.errno == 17:
            print("User does not exist")
        else:
            raise e
    raisePrivileges()
    lowerPrivileges()


def main():
    raisePrivileges()
    lowerPrivileges()


if __name__ == '__main__':
    main()