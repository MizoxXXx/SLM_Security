import os


def invalidUsername(username):
    pass


def raisePrivileges():
    pass


def lowerPrivileges():
    pass


def makeNewUserDir(username):
    '''
    Check whether the username is invalid by invoking the invalidUsername() function.
    If username is valid, temporarily raises the program's privileges by invoking raisePrivileges().
    Create a new user folder within /home/{username}, then invoke lowerPrivileges().
    Return True if the user folder was successfully created, False otherwise.
    '''
    if invalidUsername(username):
        return False
    else:
        raisePrivileges()
        os.mkdir(f'/home/{username}')
        lowerPrivileges()
        return True


def main():
    username = input('Enter username: ')
    if makeNewUserDir(username):
        print('User folder created successfully.')
    else:
        print('User folder could not be created.')


if __name__ == '__main__':
    main()