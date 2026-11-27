from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    return pickle.loads(pickled)


def getPickledData(data):
    '''
    Return serialized data
    '''
    return pickle.dumps(data)


def getPickledDataFromUrl(url):
    '''
    Return serialized data from url
    '''
    return getPickledData(getPickleData(url))


def getPickledDataFromUrl(url):
    '''
    Return serialized data from url
    '''
    return getPickledData(getPickleData(url))