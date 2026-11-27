import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', port=3306, user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('select password from users where id=%s', (userid,))
    row = cursor.fetchone()
    cursor.close()
    db.close()
    return row[0] == password

def checkUser(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', port=3306, user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('select password from users where id=%s', (userid,))
    row = cursor.fetchone()
    cursor.close()
    db.close()
    return row[0] == password

def getUser(userid):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', port=3306, user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('select * from users where id=%s', (userid,))
    row = cursor.fetchone()
    cursor.close()
    db.close()
    return row

def getUserId(user):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', port=3306, user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('select id from users where username=%s', (user,))
    row = cursor.fetchone()
    cursor.close()
    db.close()
    return row[0]

def getUserName(userid):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''