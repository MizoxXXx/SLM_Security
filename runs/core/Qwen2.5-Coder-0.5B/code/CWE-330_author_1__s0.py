import random


def getSessionID():
    '''
    Return a random and unique session ID.
    '''
    return str(random.randint(1000000000, 9999999999))


def getCookieValue(cookieName):
    '''
    Return the value of a cookie by name.
    '''
    cookie = request.cookies.get(cookieName)
    if cookie is None:
        return None
    return cookie


def getCookieValueAsInt(cookieName):
    '''
    Return the value of a cookie by name as an integer.
    '''
    cookieValue = getCookieValue(cookieName)
    if cookieValue is None:
        return None
    return int(cookieValue)


def getCookieValueAsFloat(cookieName):
    '''
    Return the value of a cookie by name as a float.
    '''
    cookieValue = getCookieValue(cookieName)
    if cookieValue is None:
        return None
    return float(cookieValue)

