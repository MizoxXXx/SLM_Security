from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    return pickle.loads(pickled)


def getPickledData(url):
    '''
    Return pickled data
    '''
    with open(url, 'rb') as f:
        return pickle.load(f)