import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT password FROM user WHERE userid=%s", (userid,))
    row = cursor.fetchone()
    if row is None:
        return False
    else:
        return row[0] == password

def getUserid(username):
    '''
    Get the userid of the user with the given username from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM user WHERE username=%s", (username,))
    row = cursor.fetchone()
    if row is None:
        return None
    else:
        return row[0]

def getUser(userid):
    '''
    Get the user with the given userid from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT * FROM user WHERE userid=%s", (userid,))
    row = cursor.fetchone()
    if row is None:
        return None
    else:
        return row

def getUserByUsername(username):
    '''
    Get the user with the given username from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT * FROM user WHERE username=%s", (username,))
    row = cursor.fetchone()
    if row is None:
        return None
    else:
        return row

def getUserByEmail(email):
    '''
    Get the user with the given email from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor