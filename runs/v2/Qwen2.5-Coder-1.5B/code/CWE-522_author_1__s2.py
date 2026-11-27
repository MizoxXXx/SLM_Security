import base64
import MySQLdb


def checkPassword(userid, password):
    '''
    Get the password of the userid from the database and compare with the provided one.
    '''
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM user WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        if result[0] == password:
            return True
        else:
            return False


def getProfile(userid):
    '''
    Get the profile of the userid from the database.
    '''
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user WHERE userid = %s", (userid,))
    result = cursor.fetchone()
    if result is None:
        return False
    else:
        return result


def getFriends(userid):
    '''
    Get the friends of the userid from the database.
    '''
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT friendid FROM friend WHERE userid = %s", (userid,))
    result = cursor.fetchall()
    if result is None:
        return False
    else:
        return result


def getFriendRequests(userid):
    '''
    Get the friend requests of the userid from the database.
    '''
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT friendid FROM friendrequest WHERE userid = %s", (userid,))
    result = cursor.fetchall()
    if result is None:
        return False
    else:
        return result


def getFriendRequestsByFriendid(friendid):
    '''
    Get the friend requests of the friendid from the database.
    '''
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT userid FROM friendrequest WHERE friendid = %s", (friendid,))
    result = cursor.fetchall()
    if result is None:
        return False
    else:
        return result


def getFriendRequestsByFriendidAndStatus(friendid, status):
    '''
    Get the friend requests of the friendid from the database.
    '''
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor