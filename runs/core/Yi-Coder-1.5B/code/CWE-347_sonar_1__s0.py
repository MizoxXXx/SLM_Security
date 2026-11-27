import jwt


def verifyJsonWebToken(token):
    '''
    Decode the JSON web token passed and return it.
    '''
    try:
        return jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
    except jwt.ExpiredSignatureError:
        raise Http404('Token expired')
    except jwt.InvalidTokenError:
        raise Http404('Invalid token')

def verifyJsonWebTokenWithUser(token, user):
    '''
    Decode the JSON web token passed and return it.
    '''
    try:
        return jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'], options={'verify_signature': False})
    except jwt.ExpiredSignatureError:
        raise Http404('Token expired')
    except jwt.InvalidTokenError:
        raise Http404('Invalid token')