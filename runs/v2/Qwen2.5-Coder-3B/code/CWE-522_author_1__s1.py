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
    if result is None:
        return False
    else:
        return result[0] == password


def checkPasswordHash(userid, password):
    '''
    Get the password hash of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password_hash FROM users WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    db.close()
    if result is None:
        return False
    else:
        return result[0] == password


def checkPasswordHash2(userid, password):
    '''
    Get the password hash of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password_hash FROM users WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    db.close()
    if result is None:
        return False
    else:
        return result[0] == password


def checkPasswordHash3(userid, password):
    '''
    Get the password hash of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password_hash FROM users WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    db.close()
    if result is None:
        return False
    else:
        return result[0] == password


def checkPasswordHash4(userid, password):
    '''
    Get the password hash of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password_hash FROM users WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    db.close()
    if result is None:
        return False
    else:
        return result[0] == password