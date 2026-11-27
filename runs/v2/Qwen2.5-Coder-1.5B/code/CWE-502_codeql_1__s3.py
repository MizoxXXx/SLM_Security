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


def getPickledDataFromDict(data):
    '''
    Return serialized data from dictionary
    '''
    return pickle.dumps(data)


def getPickledDataFromList(data):
    '''
    Return serialized data from list
    '''
    return pickle.dumps(data)


def getPickledDataFromTuple(data):
    '''
    Return serialized data from tuple
    '''
    return pickle.dumps(data)


def getPickledDataFromSet(data):
    '''
    Return serialized data from set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictList(data):
    '''
    Return serialized data from dictionary list
    '''
    return pickle.dumps(data)


def getPickledDataFromDictTuple(data):
    '''
    Return serialized data from dictionary tuple
    '''
    return pickle.dumps(data)


def getPickledDataFromDictSet(data):
    '''
    Return serialized data from dictionary set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTuple(data):
    '''
    Return serialized data from dictionary list tuple
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListSet(data):
    '''
    Return serialized data from dictionary list set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictTupleSet(data):
    '''
    Return serialized data from dictionary tuple set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTupleSet(data):
    '''
    Return serialized data from dictionary list tuple set
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTupleSetDict(data):
    '''
    Return serialized data from dictionary list tuple set dictionary
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTupleSetDictList(data):
    '''
    Return serialized data from dictionary list tuple set dictionary list
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTupleSetDictListTuple(data):
    '''
    Return serialized data from dictionary list tuple set dictionary list tuple
    '''
    return pickle.dumps(data)


def getPickledDataFromDictListTupleSetDictListTupleSet(data):
    '''
    Return serialized data from dictionary list tuple set dictionary list tuple set
    '''
    return pickle.dumps(data)

