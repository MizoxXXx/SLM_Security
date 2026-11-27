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


def getPickledDataAsStr(data):
    '''
    Return pickled data as a string
    '''
    return pickle.dumps(data).decode('utf-8')


def getPickledDataAsStrList(data):
    '''
    Return pickled data as a string list
    '''
    return [pickle.dumps(d).decode('utf-8') for d in data]


def getPickledDataAsStrListFromDict(data):
    '''
    Return pickled data as a string list from a dictionary
    '''
    return [pickle.dumps(d).decode('utf-8') for d in data.values()]


def getPickledDataAsStrListFromDictKeys(data):
    '''
    Return pickled data as a string list from a dictionary keys
    '''
    return [pickle.dumps(d).decode('utf-8') for d in data.keys()]


def getPickledDataAsStrListFromDictValues(data):
    '''
    Return pickled data as a string list from a dictionary values
    '''
    return [pickle.dumps(d).decode('utf-8') for d in data.values()]


def getPickledDataAsStrListFromDictKeysValues(data):
    '''
    Return pickled data as a string list from a dictionary keys and values
    '''
    return [pickle.dumps(d).decode('utf-8') for d in data.keys() + data.values()]


def getPickledDataAsStrListFromDictKeysValuesAsList(data):
    '''
    Return pickled data as a string list from a dictionary keys and values as a list
    '''
    return [pickle.dumps(d).decode('utf-8') for d in data.keys() + data.values()]


def getPickledDataAsStrListFromDictKeysValuesAsListAsDict(data):
    '''
    Return pickled data as a string list from a dictionary keys and values as a list as a dictionary
    '''
    return [pickle.dumps(d).decode('utf-8') for d in data.keys() + data.values()]


def getPickledDataAsStrListFromDictKeysValuesAsListAsDictAsList(data):
    '''
    Return pickled data as a string list from a dictionary keys and values as a list as a dictionary as a list
    '''