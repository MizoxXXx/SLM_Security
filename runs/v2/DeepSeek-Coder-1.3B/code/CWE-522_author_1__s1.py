import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password FROM user WHERE userid=%s", (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0] == password


def getUserid(userid):
    '''
    Get the userid of the user from the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM user WHERE userid=%s", (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getUseridByToken(token):
    '''
    Get the userid of the user from the database by the token.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM user WHERE token=%s", (token,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getUseridByEmail(email):
    '''
    Get the userid of the user from the database by the email.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM user WHERE email=%s", (email,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getUseridByName(name):
    '''
    Get the userid of the user from the database by the name.
    '''