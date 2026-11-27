import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password FROM users WHERE userid = '%s'" % userid)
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
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM users WHERE userid = '%s'" % userid)
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return True


def addUser(userid, password):
    '''
    Add a new user to the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("INSERT INTO users (userid, password) VALUES ('%s', '%s')" % (userid, password))
    db.commit()


def addImage(userid, image):
    '''
    Add an image to the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("INSERT INTO images (userid, image) VALUES ('%s', '%s')" % (userid, image))
    db.commit()


def getImage(userid):
    '''
    Get an image from the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT image FROM images WHERE userid = '%s'" % userid)
    result = cursor.fetchone()
    if result is None:
        return None
    else:
        return result[0]


def getImages():
    '''
    Get all images from the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid, image FROM images")
    result = cursor.fetchall()
    return result


def getImagesByUser(userid):
    '''
    Get all images from the database for a specific user.
    '''