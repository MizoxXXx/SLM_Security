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
    Return pickled data from dict
    '''
    return pickle.dumps(data)


def getPickledDataFromList(data):
    '''
    Return pickled data from list
    '''
    return pickle.dumps(data)


def getPickledDataFromTuple(data):
    '''
    Return pickled data from tuple
    '''
    return pickle.dumps(data)


def getPickledDataFromSet(data):
    '''
    Return pickled data from set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictWithList(data):
    '''
    Return pickled data from dict with list
    '''
    return pickle.dumps(data)


def getPickledDataFromDictWithTuple(data):
    '''
    Return pickled data from dict with tuple
    '''
    return pickle.dumps(data)


def getPickledDataFromDictWithSet(data):
    '''
    Return pickled data from dict with set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictWithDict(data):
    '''
    Return pickled data from dict with dict
    '''
    return pickle.dumps(data)


def getPickledDataFromDictWithListWithTuple(data):
    '''
    Return pickled data from dict with list with tuple
    '''
    return pickle.dumps(data)


def getPickledDataFromDictWithListWithSet(data):
    '''
    Return pickled data from dict with list with set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictWithTupleWithSet(data):
    '''
    Return pickled data from dict with tuple with set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictWithDictWithSet(data):
    '''
    Return pickled data from dict with dict with set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictWithListWithTupleWithSet(data):
    '''
    Return pickled data from dict with list with tuple with set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictWithListWithTupleWithDict(data):
    '''
    Return pickled data from dict with list with tuple with dict
    '''
    return pickle.dumps(data)

