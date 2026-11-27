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
    db.close()
    if result is not None:
        return result[0] == password
    else:
        return False


def checkEmail(email):
    '''
    Get the email of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT email FROM users WHERE email = %s", (email,))
    result = cursor.fetchone()
    db.close()
    if result is not None:
        return result[0] == email
    else:
        return False


def checkUsername(username):
    '''
    Get the username of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    db.close()
    if result is not None:
        return result[0] == username
    else:
        return False


def checkUsernameAndPassword(username, password):
    '''
    Get the username of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT username, password FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    db.close()
    if result is not None:
        return result[0] == username and result[1] == password
    else:
        return False


def checkUsernameAndPassword2(username, password):
    '''
    Get the username of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT username, password FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    db.close()
    if result is not None:
        return result[0] == username and result[1] == password