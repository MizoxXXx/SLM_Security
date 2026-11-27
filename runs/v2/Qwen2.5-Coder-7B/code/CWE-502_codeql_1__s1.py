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


def getPickledDataFromDict(data):
    '''
    Return pickled data from a dict
    '''
    return pickle.dumps(data, protocol=2)