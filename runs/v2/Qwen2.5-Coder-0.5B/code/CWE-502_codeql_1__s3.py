from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    return pickle.loads(pickled)


def getJsonData(json):
    '''
    Return deserialized data
    '''
    return json.loads(json)