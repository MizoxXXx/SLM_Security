import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    sql = "SELECT password FROM users WHERE userid = '%s'" % (userid)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        if result[0] == password:
            return True
        else:
            return False


def checkUsername(username):
    '''
    Check if the username is already in the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    sql = "SELECT username FROM users WHERE username = '%s'" % (username)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is None:
        return True
    else:
        return False


def register(userid, username, password):
    '''
    Register a new user into the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    sql = "INSERT INTO users (userid, username, password) VALUES ('%s', '%s', '%s')" % (userid, username, password)
    cursor.execute(sql)
    db.commit()
    db.close()


def login(userid, password):
    '''
    Login the user into the system.
    '''
    if checkPassword(userid, password):
        return True
    else:
        return False


def getProfile(userid):
    '''
    Get the profile of the user.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    sql = "SELECT * FROM users WHERE userid = '%s'" % (userid)
    cursor.execute(sql)
    result = cursor.fetchone()
    db.close()
    return result


def getFriends(userid):
    '''
    Get the friends of the user.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    sql = "SELECT * FROM friends WHERE userid = '%s'" % (userid)
    cursor.execute(sql)
    result = cursor.fetchall()
    db.close()
    return result


def getFriendRequests(userid):
    '''
    Get the friend requests of the user.
    '''