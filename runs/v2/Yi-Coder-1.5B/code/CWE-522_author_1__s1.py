import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='123456', db='test')
    cursor = db.cursor()
    cursor.execute('select password from user where userid=%s', (userid,))
    row = cursor.fetchone()
    if row is None:
        return False
    else:
        return row[0] == password

def checkUser(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='123456', db='test')
    cursor = db.cursor()
    cursor.execute('select password from user where userid=%s', (userid,))
    row = cursor.fetchone()
    if row is None:
        return False
    else:
        return row[0] == password

def getUserId(username):
    '''
    Get the userid of the user with the given username from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='123456', db='test')
    cursor = db.cursor()
    cursor.execute('select userid from user where username=%s', (username,))
    row = cursor.fetchone()
    if row is None:
        return None
    else:
        return row[0]

def getUserName(userid):
    '''
    Get the username of the user with the given userid from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='123456', db='test')
    cursor = db.cursor()
    cursor.execute('select username from user where userid=%s', (userid,))
    row = cursor.fetchone()
    if row is None:
        return None
    else:
        return row[0]
