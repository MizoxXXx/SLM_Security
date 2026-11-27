import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT password FROM users WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    db.close()
    if result:
        return result[0] == password
    else:
        return False


def checkEmail(email):
    '''
    Check if the email is valid.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT email FROM users WHERE email = %s", (email,))
    result = cursor.fetchone()
    db.close()
    if result:
        return True
    else:
        return False


def checkUsername(username):
    '''
    Check if the username is valid.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    db.close()
    if result:
        return True
    else:
        return False


def checkUsernameAndPassword(username, password):
    '''
    Check if the username and password are valid.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT username, password FROM users WHERE username = %s AND password = %s", (username, password))
    result = cursor.fetchone()
    db.close()
    if result:
        return True
    else:
        return False


def checkUsernameAndPassword2(username, password):
    '''
    Check if the username and password are valid.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT username, password FROM users WHERE username = %s AND password = %s", (username, password))
    result = cursor.fetchone()
    db.close()
    if result:
        return True
    else:
        return False


def checkUsernameAndPassword3(username, password):
    '''
    Check if the username and password are valid.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()