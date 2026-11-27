import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "SELECT password FROM users WHERE userid = '%s'" % userid
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        if base64.b64encode(password) == result[0]:
            return True
        else:
            return False


def addUser(userid, password):
    '''
    Add a new user to the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "INSERT INTO users (userid, password) VALUES ('%s', '%s')" % (userid, base64.b64encode(password))
    try:
        cursor.execute(sql)
        db.commit()
    except:
        db.rollback()
    db.close()


def deleteUser(userid):
    '''
    Delete the user from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "DELETE FROM users WHERE userid = '%s'" % userid
    try:
        cursor.execute(sql)
        db.commit()
    except:
        db.rollback()
    db.close()


def getUser(userid):
    '''
    Get the password of the userid from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "SELECT password FROM users WHERE userid = '%s'" % userid
    cursor.execute(sql)
    result = cursor.fetchone()
    db.close()
    if result is None:
        return None
    else:
        return result[0]

