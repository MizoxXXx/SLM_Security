import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('SELECT password FROM users WHERE id=%s', (userid,))
    row = cursor.fetchone()
    cursor.close()
    db.close()
    return row[0] == password

def getUser(userid):
    '''
    Get the user from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE id=%s', (userid,))
    row = cursor.fetchone()
    cursor.close()
    db.close()
    return row

def getUserId(username):
    '''
    Get the userid from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('SELECT id FROM users WHERE username=%s', (username,))
    row = cursor.fetchone()
    cursor.close()
    db.close()
    return row[0]

def getUserName(userid):
    '''
    Get the username from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('SELECT username FROM users WHERE id=%s', (userid,))
    row = cursor.fetchone()
    cursor.close()
    db.close()
    return row[0]

def getUserPassword(userid):
    '''
    Get the password from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('SELECT password FROM users WHERE id=%s', (userid,))
    row = cursor.fetchone()