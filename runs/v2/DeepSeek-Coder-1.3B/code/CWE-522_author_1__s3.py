import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    sql = "SELECT password FROM user WHERE userid=%s"
    cursor.execute(sql, (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0] == password


def getUserId(userid):
    '''
    Get the userid from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    sql = "SELECT userid FROM user WHERE userid=%s"
    cursor.execute(sql, (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getUserIdByEmail(email):
    '''
    Get the userid from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    sql = "SELECT userid FROM user WHERE email=%s"
    cursor.execute(sql, (email,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getUserIdByToken(token):
    '''
    Get the userid from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    sql = "SELECT userid FROM user WHERE token=%s"
    cursor.execute(sql, (token,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getUserIdByName(name):
    '''
    Get the userid from the database.
    '''
    db = MySQLdb.connect