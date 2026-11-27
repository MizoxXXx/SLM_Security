import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    sql = "SELECT password FROM user WHERE userid=%s"
    cursor.execute(sql, (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0] == password


def getUserid(userid):
    '''
    Get the userid of the user from the database.
    '''
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    sql = "SELECT userid FROM user WHERE userid=%s"
    cursor.execute(sql, (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result[0]


def getUseridFromSession(session):
    '''
    Get the userid of the user from the session.
    '''
    userid = session.get('userid')
    if userid is None:
        return False
    else:
        return userid


def getUseridFromCookie(cookie):
    '''
    Get the userid of the user from the cookie.
    '''
    userid = base64.b64decode(cookie)
    if userid is None:
        return False
    else:
        return userid


def getUseridFromForm(form):
    '''
    Get the userid of the user from the form.
    '''
    userid = form.get('userid')
    if userid is None:
        return False
    else:
        return userid


def getUseridFromRequest(request):
    '''
    Get the userid of the user from the request.
    '''
    userid = request.form.get('userid')
    if userid is None:
        return False
    else:
        return userid

