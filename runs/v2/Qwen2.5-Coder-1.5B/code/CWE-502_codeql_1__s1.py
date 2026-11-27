from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    return pickle.loads(pickled)


def getPickledData(data):
    '''
    Return pickled data
    '''
    return pickle.dumps(data)


def getURLPattern(pattern):
    '''
    Return the URL pattern
    '''
    return url(pattern[0], pattern[1], name=pattern[2])


def getURLPatterns(patterns):
    '''
    Return the URL patterns
    '''
    return [getURLPattern(pattern) for pattern in patterns]