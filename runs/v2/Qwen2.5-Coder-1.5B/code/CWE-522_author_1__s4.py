import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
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


def checkUser(userid):
    '''
    Check if the userid exists in the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "SELECT userid FROM users WHERE userid = '%s'" % (userid)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return True


def insertUser(userid, password):
    '''
    Insert the userid and password into the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "INSERT INTO users (userid, password) VALUES ('%s', '%s')" % (userid, password)
    try:
        cursor.execute(sql)
        db.commit()
    except:
        db.rollback()


def insertImage(userid, image):
    '''
    Insert the image into the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "INSERT INTO images (userid, image) VALUES ('%s', '%s')" % (userid, image)
    try:
        cursor.execute(sql)
        db.commit()
    except:
        db.rollback()


def getImage(userid):
    '''
    Get the image of the userid from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "SELECT image FROM images WHERE userid = '%s'" % (userid)
    cursor.execute(sql)
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getImageName(userid):
    '''
    Get the image name of the userid from the database.
    '''
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    sql = "SELECT image_name FROM images WHERE userid = '%s'" % (userid)
    cursor.execute