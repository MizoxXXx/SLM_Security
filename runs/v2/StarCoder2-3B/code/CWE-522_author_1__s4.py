import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password FROM users WHERE userid = %s", (userid))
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
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM users WHERE userid = %s", (userid))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return True


def addUser(userid, password):
    '''
    Add a new user to the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("INSERT INTO users (userid, password) VALUES (%s, %s)", (userid, password))
    db.commit()


def getUserId(userid):
    '''
    Get the userid of the user from the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM users WHERE userid = %s", (userid))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getPassword(userid):
    '''
    Get the password of the user from the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password FROM users WHERE userid = %s", (userid))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getUserIdFromPassword(password):
    '''
    Get the userid of the user from the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor