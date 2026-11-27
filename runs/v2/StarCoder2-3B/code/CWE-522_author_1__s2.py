import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect("localhost", "root", "", "users")
    cursor = db.cursor()
    sql = "SELECT password FROM users WHERE userid = %s" % (userid)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is not None:
        if result[0] == password:
            return True
    return False


def getUserId(username):
    '''
    Get the userid of the username from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "", "users")
    cursor = db.cursor()
    sql = "SELECT userid FROM users WHERE username = %s" % (username)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is not None:
        return result[0]
    return None


def getUsername(userid):
    '''
    Get the username of the userid from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "", "users")
    cursor = db.cursor()
    sql = "SELECT username FROM users WHERE userid = %s" % (userid)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is not None:
        return result[0]
    return None


def getPassword(userid):
    '''
    Get the password of the userid from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "", "users")
    cursor = db.cursor()
    sql = "SELECT password FROM users WHERE userid = %s" % (userid)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is not None:
        return result[0]
    return None


def getSalt(userid):
    '''
    Get the salt of the userid from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "", "users")
    cursor = db.cursor()
    sql = "SELECT salt FROM users WHERE userid = %s" % (userid)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is not None:
        return result[0]
    return None


def getSalt(userid):
    '''
    Get the salt of the userid from the database.
    '''