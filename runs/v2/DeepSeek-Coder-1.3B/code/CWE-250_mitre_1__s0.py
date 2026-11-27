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
    pass


def removeUserDir(username):
    '''
    Remove the directory at the /home/ directory for the given username.
    Before removing the directory increase the privilege using raisePrivileges(),
    then lower the privilege using lowerPrivileges() after removing the directory.
    Handle the exception if the directory does not exist.
    '''
    pass


def main():
    username = input("Enter username: ")
    if username == "":
        print("Username cannot be empty")
        return
    if username in os.listdir("/home/"):
        print("Username already exists")
        return
    makeNewUserDir(username)
    removeUserDir(username)


if __name__ == "__main__":
    main()