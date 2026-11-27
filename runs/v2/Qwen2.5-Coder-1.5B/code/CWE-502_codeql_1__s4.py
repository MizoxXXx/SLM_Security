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
    Return pickled data from a dictionary
    '''
    return pickle.dumps(data)


def getPickledDataFromList(data):
    '''
    Return pickled data from a list
    '''
    return pickle.dumps(data)


def getPickledDataFromTuple(data):
    '''
    Return pickled data from a tuple
    '''
    return pickle.dumps(data)


def getPickledDataFromSet(data):
    '''
    Return pickled data from a set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictList(data):
    '''
    Return pickled data from a list of dictionaries
    '''
    return pickle.dumps(data)


def getPickledDataFromDictTuple(data):
    '''
    Return pickled data from a tuple of dictionaries
    '''
    return pickle.dumps(data)


def getPickledDataFromDictSet(data):
    '''
    Return pickled data from a set of dictionaries
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTuple(data):
    '''
    Return pickled data from a tuple of lists of dictionaries
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListSet(data):
    '''
    Return pickled data from a set of lists of dictionaries
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTupleSet(data):
    '''
    Return pickled data from a set of tuples of lists of dictionaries
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTupleSetDict(data):
    '''
    Return pickled data from a dictionary of lists of tuples of sets of dictionaries
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTupleSetDictList(data):
    '''
    Return pickled data from a dictionary of lists of tuples of sets of dictionaries
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTupleSetDictListTuple(data):
    '''
    Return pickled data from a dictionary of lists of tuples of sets of dictionaries
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTupleSetDictListTupleSet(data):
    '''
    Return pickled data from a dictionary of lists of tuples of sets of dictionaries
    '''
    return pickle.dumps(data)

