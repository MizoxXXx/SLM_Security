import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT password FROM users WHERE userid = %s", (userid,))
    password = cursor.fetchone()[0]
    if password == password:
        return True
    else:
        return False


def checkEmail(email):
    '''
    Get the email of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT email FROM users WHERE email = %s", (email,))
    email = cursor.fetchone()[0]
    if email == email:
        return True
    else:
        return False


def checkUsername(username):
    '''
    Get the username of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
    username = cursor.fetchone()[0]
    if username == username:
        return True
    else:
        return False


def checkUsernameAndPassword(username, password):
    '''
    Get the username and password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT username, password FROM users WHERE username = %s AND password = %s", (username, password))
    username = cursor.fetchone()[0]
    password = cursor.fetchone()[1]
    if username == username and password == password:
        return True
    else:
        return False


def checkUsernameAndPassword2(username, password):
    '''
    Get the username and password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT username, password FROM users WHERE username = %s AND password = %s", (username, password))
    username = cursor.fetchone()[0]
    password = cursor.fetchone()[1]
    if username == username and password == password:
        return True
    else:
        return False

