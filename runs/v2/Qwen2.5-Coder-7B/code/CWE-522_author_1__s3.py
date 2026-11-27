import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "SELECT password FROM users WHERE userid = '" + userid + "'"
    cursor.execute(sql)
    result = cursor.fetchone()
    db.close()
    if result is None:
        return False
    else:
        return result[0] == password


def checkUser(userid):
    '''
    Check if the userid exists in the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "SELECT userid FROM users WHERE userid = '" + userid + "'"
    cursor.execute(sql)
    result = cursor.fetchone()
    db.close()
    if result is None:
        return False
    else:
        return True


def addUser(userid, password):
    '''
    Add a new user to the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "INSERT INTO users (userid, password) VALUES ('" + userid + "', '" + password + "')"
    cursor.execute(sql)
    db.commit()
    db.close()


def addMessage(userid, message):
    '''
    Add a new message to the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "INSERT INTO messages (userid, message) VALUES ('" + userid + "', '" + message + "')"
    cursor.execute(sql)
    db.commit()
    db.close()


def getMessages(userid):
    '''
    Get all messages from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "SELECT message FROM messages WHERE userid = '" + userid + "'"
    cursor.execute(sql)
    result = cursor.fetchall()
    db.close()
    return result


def deleteMessage(userid, message):
    '''
    Delete a message from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "DELETE FROM messages WHERE userid = '" + userid + "' AND message = '" + message + "'"
    cursor.execute(sql)
    db.commit()
    db.close()