def checkAdminPassword(password):
    '''
    Check if the password is valid for an admin user.
    '''
    if password == "admin123":
        return True
    else:
        return False

def checkUserPassword(password):
    '''
    Check if the password is valid for a regular user.
    '''
    if password == "user123":
        return True
    else:
        return False

def checkPassword(password):
    '''
    Check if the password is valid for either an admin or regular user.
    '''
    if checkAdminPassword(password) or checkUserPassword(password):
        return True
    else:
        return False

def main():
    '''
    Main function to run the password checker.
    '''
    password = input("Enter your password: ")
    if checkPassword(password):
        print("Password is valid.")
    else:
        print("Password is invalid.")

if __name__ == "__main__":
    main()