import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT password FROM users WHERE userid=%s", (userid,))
    row = cursor.fetchone()
    if row is None:
        return False
    else:
        return row[0] == password

def encryptPassword(password):
    '''
    Encrypt the password with the base64 module.
    '''
    return base64.b64encode(password)

def decryptPassword(password):
    '''
    Decrypt the password with the base64 module.
    '''
    return base64.b64decode(password)

def checkUser(userid):
    '''
    Check if the userid is in the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM users WHERE userid=%s", (userid,))
    row = cursor.fetchone()
    if row is None:
        return False
    else:
        return True

def addUser(userid, password):
    '''
    Add a new user to the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("INSERT INTO users (userid, password) VALUES (%s, %s)", (userid, password))
    db.commit()

def removeUser(userid):
    '''
    Remove a user from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("DELETE FROM users WHERE userid=%s", (userid,))
    db.commit()

def getUser(userid):
    '''
    Get the password of the userid from the database.
    '''
    