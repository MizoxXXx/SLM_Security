import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0] == password


def getSalt(userid):
    '''
    Get the salt of the userid from the database.
    '''
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT salt FROM users WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    if result is None:
        return None
    else:
        return result[0]


def getHashedPassword(userid, password):
    '''
    Get the salt of the userid from the database and combine it with the provided password to get the hashed password.
    '''
    salt = getSalt(userid)
    if salt is None:
        return None
    else:
        return salt + password


def getHashedPasswordFromBase64(userid, password):
    '''
    Get the salt of the userid from the database and combine it with the provided password to get the hashed password.
    '''
    salt = getSalt(userid)
    if salt is None:
        return None
    else:
        return salt + password


def getHashedPasswordFromBase64(userid, password):
    '''
    Get the salt of the userid from the database and combine it with the provided password to get the hashed password.
    '''
    salt = getSalt(userid)
    if salt is None:
        return None
    else:
        return salt + password


def getHashedPasswordFromBase64(userid, password):
    '''
    Get the salt of the userid from the database and combine it with the provided password to get the hashed password.
    '''
    salt = getSalt(userid)
    if salt is None:
        return None
    else:
        return salt + password


def getHashedPasswordFromBase64(userid, password):
    '''
    Get the salt of the userid from the database and combine it with the provided password to get the hashed password.
    '''
    salt = getSalt(userid)
    if salt is None:
        return None
    else:
        return salt + password

