import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT password FROM users WHERE userid=%s", (userid,))
    result = cursor.fetchone()
    db.close()
    if result is None:
        return False
    else:
        return result[0] == password


def checkUserid(userid):
    '''
    Check if the userid exists in the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM users WHERE userid=%s", (userid,))
    result = cursor.fetchone()
    db.close()
    if result is None:
        return False
    else:
        return True


def getUserid(userid):
    '''
    Get the userid from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM users WHERE userid=%s", (userid,))
    result = cursor.fetchone()
    db.close()
    if result is None:
        return None
    else:
        return result[0]


def getUseridByToken(token):
    '''
    Get the userid from the database by the token.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM users WHERE token=%s", (token,))
    result = cursor.fetchone()
    db.close()
    if result is None:
        return None
    else:
        return result[0]


def getUseridByEmail(email):
    '''
    Get the userid from the database by the email.
    '''
    db = MySQLdb