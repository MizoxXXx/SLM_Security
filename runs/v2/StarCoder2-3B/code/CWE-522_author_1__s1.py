import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password FROM user WHERE userid = '%s'" % userid)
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
    Check if the userid is in the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM user WHERE userid = '%s'" % userid)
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
    cursor.execute("INSERT INTO user (userid, password) VALUES ('%s', '%s')" % (userid, password))
    db.commit()
    db.close()


def addMessage(userid, message):
    '''
    Add a new message to the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("INSERT INTO message (userid, message) VALUES ('%s', '%s')" % (userid, message))
    db.commit()
    db.close()


def getMessages(userid):
    '''
    Get all messages of the user from the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT message FROM message WHERE userid = '%s'" % userid)
    result = cursor.fetchall()
    db.close()
    return result


def getUsers():
    '''
    Get all users from the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM user")