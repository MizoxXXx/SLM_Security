import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    sql = "SELECT password FROM users WHERE userid = %s"
    cursor.execute(sql, (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0] == password


def checkEmail(email):
    '''
    Check if the email is already in the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    sql = "SELECT email FROM users WHERE email = %s"
    cursor.execute(sql, (email,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return True


def checkUsername(username):
    '''
    Check if the username is already in the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    sql = "SELECT username FROM users WHERE username = %s"
    cursor.execute(sql, (username,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return True


def checkPhone(phone):
    '''
    Check if the phone is already in the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    sql = "SELECT phone FROM users WHERE phone = %s"
    cursor.execute(sql, (phone,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return True


def checkEmailOrPhone(email, phone):
    '''
    Check if the email or phone is already in the database.
    '''
    db = MySQLdb.connect(host="localhost", user="root", passwd="root", db="test")
    cursor = db.cursor()
    sql = "SELECT email, phone FROM users WHERE email = %s OR phone = %s"
    cursor.execute(sql, (email, phone))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return True


def checkEmailOrPhoneOrUsername(email, phone, username):
    '''
    Check if the email or phone or username is already in the database.
    '''