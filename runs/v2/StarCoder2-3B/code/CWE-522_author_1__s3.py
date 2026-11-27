import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="mydb")
    cursor = db.cursor()
    sql = "SELECT password FROM user WHERE userid = '%s'" % (userid)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        if result[0] == password:
            return True
        else:
            return False


def checkUser(userid):
    '''
    Check if the userid exists in the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="mydb")
    cursor = db.cursor()
    sql = "SELECT userid FROM user WHERE userid = '%s'" % (userid)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return True


def createUser(userid, password):
    '''
    Create a new user in the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="mydb")
    cursor = db.cursor()
    sql = "INSERT INTO user (userid, password) VALUES ('%s', '%s')" % (userid, password)
    try:
        cursor.execute(sql)
        db.commit()
    except:
        db.rollback()


def createSession(userid):
    '''
    Create a new session for the user.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="mydb")
    cursor = db.cursor()
    sql = "INSERT INTO session (userid) VALUES ('%s')" % (userid)
    try:
        cursor.execute(sql)
        db.commit()
    except:
        db.rollback()


def getSession(userid):
    '''
    Get the sessionid of the user.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="mydb")
    cursor = db.cursor()
    sql = "SELECT sessionid FROM session WHERE userid = '%s'" % (userid)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]

