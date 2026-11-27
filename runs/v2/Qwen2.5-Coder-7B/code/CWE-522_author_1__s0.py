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
        return result[0] == password


def checkUser(userid):
    '''
    Check if the userid exists in the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "SELECT userid FROM users WHERE userid = '%s'" % userid
    cursor.execute(sql)
    result = cursor.fetchone()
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
    sql = "INSERT INTO users (userid, password) VALUES ('%s', '%s')" % (userid, password)
    cursor.execute(sql)
    db.commit()
    db.close()


def addData(userid, data):
    '''
    Add a new data to the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "INSERT INTO data (userid, data) VALUES ('%s', '%s')" % (userid, data)
    cursor.execute(sql)
    db.commit()
    db.close()


def getData(userid):
    '''
    Get the data of the userid from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "SELECT data FROM data WHERE userid = '%s'" % userid
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is None:
        return None
    else:
        return result[0]


def getBase64Data(userid):
    '''
    Get the base64 data of the userid from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "SELECT data FROM data WHERE userid = '%s'" % userid
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is None:
        return None
    else:
        return base