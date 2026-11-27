import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    sql = "SELECT password FROM user WHERE userid = %s"
    cursor.execute(sql, (userid,))
    result = cursor.fetchone()
    if result == None:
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
    sql = "SELECT userid FROM user WHERE userid = %s"
    cursor.execute(sql, (userid,))
    result = cursor.fetchone()
    if result == None:
        return False
    else:
        return True

def addUser(userid, password):
    '''
    Add a new user to the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    sql = "INSERT INTO user(userid, password) VALUES(%s, %s)"
    cursor.execute(sql, (userid, password))
    db.commit()

def addMessage(userid, message):
    '''
    Add a new message to the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    sql = "INSERT INTO message(userid, message) VALUES(%s, %s)"
    cursor.execute(sql, (userid, message))
    db.commit()

def getMessages(userid):
    '''
    Get all the messages of the userid from the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    sql = "SELECT message FROM message WHERE userid = %s"
    cursor.execute(sql, (userid,))
    result = cursor.fetchall()
    if result == None:
        return False
    else:
        return result

def deleteUser(userid):
    '''
    Delete the user from the database.
    '''