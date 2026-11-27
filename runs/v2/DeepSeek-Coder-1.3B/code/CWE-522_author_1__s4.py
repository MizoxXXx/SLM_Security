import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password FROM users WHERE userid=%s", (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0] == password


def getUserId(userid):
    '''
    Get the userid from the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM users WHERE userid=%s", (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getUserIdFromCookie(cookie):
    '''
    Get the userid from the cookie.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM cookies WHERE cookie=%s", (cookie,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getUserIdFromSession(session):
    '''
    Get the userid from the session.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM sessions WHERE session=%s", (session,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getUserIdFromSession(session):
    '''
    Get the userid from the session.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()