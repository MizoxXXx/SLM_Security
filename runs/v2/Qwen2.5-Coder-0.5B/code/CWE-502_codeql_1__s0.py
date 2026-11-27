from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    return pickle.loads(pickled)


def getPickledData():
    '''
    Return pickled data
    '''
    return pickle.dumps('')


def getPickledDataFromRequest(request):
    '''
    Return pickled data from request
    '''
    return request.body