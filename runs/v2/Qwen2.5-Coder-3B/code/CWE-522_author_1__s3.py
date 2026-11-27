import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT password FROM users WHERE userid = %s", (userid,))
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
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT userid FROM users WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    db.close()
    if result is None:
        return False
    else:
        return True


def registerUser(userid, password):
    '''
    Register a new user with the provided userid and password.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("INSERT INTO users (userid, password) VALUES (%s, %s)", (userid, password))
    db.commit()
    db.close()


def registerUserWithPicture(userid, password, picture):
    '''
    Register a new user with the provided userid, password and picture.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("INSERT INTO users (userid, password, picture) VALUES (%s, %s, %s)", (userid, password, picture))
    db.commit()
    db.close()


def getUserPicture(userid):
    '''
    Get the picture of the userid from the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT picture FROM users WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    db.close()
    if result is None:
        return None
    else:
        return result[0]


def getUserPictureBase64(userid):
    '''
    Get the picture of the userid from the database and convert it to base64.
    '''
    picture = getUserPicture(userid)
    if picture is None:
        return None
    else:
        return base64.b64encode(picture)