import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect("localhost", "root", "123456", "test")
    cursor = db.cursor()
    sql = "SELECT password FROM users WHERE userid = '%s'" % userid
    cursor.execute(sql)
    result = cursor.fetchone()
    db.close()
    if result[0] == password:
        return True
    else:
        return False


def checkUser(userid):
    '''
    Check if the userid exists in the database.
    '''
    db = MySQLdb.connect("localhost", "root", "123456", "test")
    cursor = db.cursor()
    sql = "SELECT userid FROM users WHERE userid = '%s'" % userid
    cursor.execute(sql)
    result = cursor.fetchone()
    db.close()
    if result:
        return True
    else:
        return False


def addUser(userid, password):
    '''
    Add a new user to the database.
    '''
    db = MySQLdb.connect("localhost", "root", "123456", "test")
    cursor = db.cursor()
    sql = "INSERT INTO users (userid, password) VALUES ('%s', '%s')" % (userid, password)
    cursor.execute(sql)
    db.commit()
    db.close()


def addImage(userid, image):
    '''
    Add a new image to the database.
    '''
    db = MySQLdb.connect("localhost", "root", "123456", "test")
    cursor = db.cursor()
    sql = "INSERT INTO images (userid, image) VALUES ('%s', '%s')" % (userid, image)
    cursor.execute(sql)
    db.commit()
    db.close()


def getImage(userid):
    '''
    Get the image of the userid from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "123456", "test")
    cursor = db.cursor()
    sql = "SELECT image FROM images WHERE userid = '%s'" % userid
    cursor.execute(sql)
    result = cursor.fetchone()
    db.close()
    if result:
        return result[0]
    else:
        return None


def getImages():
    '''
    Get all the images from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "123456", "test")
    cursor = db.cursor()
    sql = "SELECT image FROM images"
    cursor.execute(sql)