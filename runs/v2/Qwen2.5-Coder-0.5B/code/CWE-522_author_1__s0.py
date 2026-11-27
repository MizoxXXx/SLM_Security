import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password FROM users WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    return result[0] == password


def checkEmail(email):
    '''
    Get the email of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT email FROM users WHERE email = %s", (email,))
    result = cursor.fetchone()
    if result is None:
        return False
    return result[0] == email


def checkUsername(username):
    '''
    Get the username of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    if result is None:
        return False
    return result[0] == username


def checkUsernameAndPassword(username, password):
    '''
    Get the username and password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT username, password FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    if result is None:
        return False
    return result[0] == username and result[1] == password


def checkUsernameAndPassword2(username, password):
    '''
    Get the username and password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT username, password FROM users WHERE username = %s AND password = %s", (username, password))
    result = cursor.fetchone()
    if result is None:
        return False
    return result[0] == username and result[1] == password

