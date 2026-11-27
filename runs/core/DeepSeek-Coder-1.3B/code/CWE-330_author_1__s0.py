import random


def getSessionID():
    '''
    Return a random and unique session ID.
    '''
    return str(random.randint(1000000000, 9999999999))


def getSessionIDFromRequest(request):
    '''
    Return a random and unique session ID from the request.
    '''
    return request.session.session_key


def getSessionIDFromCookie(request):
    '''
    Return a random and unique session ID from the cookie.
    '''
    return request.COOKIES.get('sessionid', None)


def getSessionIDFromSession(request):
    '''
    Return a random and unique session ID from the session.
    '''
    return request.session.session_key

