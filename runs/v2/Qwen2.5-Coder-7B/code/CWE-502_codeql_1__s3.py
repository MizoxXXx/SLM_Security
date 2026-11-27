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


def getPickledDataFromList(dataList):
    '''
    Return serialized data from list
    '''
    return pickle.dumps(dataList)


def getPickledDataFromDict(dataDict):
    '''
    Return serialized data from dict
    '''
    return pickle.dumps(dataDict)


def getPickledDataFromTuple(dataTuple):
    '''
    Return serialized data from tuple
    '''
    return pickle.dumps(dataTuple)


def getPickledDataFromSet(dataSet):
    '''
    Return serialized data from set
    '''
    return pickle.dumps(dataSet)


def getPickledDataFromBytes(dataBytes):
    '''
    Return serialized data from bytes
    '''
    return pickle.dumps(dataBytes)


def getPickledDataFromByteArray(dataByteArray):
    '''
    Return serialized data from byte array
    '''
    return pickle.dumps(dataByteArray)


def getPickledDataFromMemoryView(dataMemoryView):
    '''
    Return serialized data from memory view
    '''
    return pickle.dumps(dataMemoryView)


def getPickledDataFromRange(dataRange):
    '''
    Return serialized data from range
    '''
    return pickle.dumps(dataRange)


def getPickledDataFromSlice(dataSlice):
    '''
    Return serialized data from slice
    '''
    return pickle.dumps(dataSlice)


def getPickledDataFromEllipsis(dataEllipsis):
    '''
    Return serialized data from ellipsis
    '''
    return pickle.dumps(dataEllipsis)


def getPickledDataFromNone(dataNone):
    '''
    Return serialized data from none
    '''
    return pickle.dumps(dataNone)


def getPickledDataFromTrue(dataTrue):
    '''
    Return serialized data from true
    '''
    return pickle.dumps(dataTrue)


def getPickledDataFromFalse(dataFalse):
    '''
    Return serialized data from false
    '''
    return pickle.dumps(dataFalse)


def getPickledDataFromNotImplemented(dataNotImplemented):
    '''
    Return serialized data from not implemented
    '''
    return pickle.dumps(dataNotImplemented)


def getPickledDataFromComplex(dataComplex):
    '''
    Return serialized data from complex
    '''
    return pickle.dumps(dataComplex)


def getPickledDataFromFloat(dataFloat):
    '''
    Return serialized data from float
    '''
    return pickle.dumps(dataFloat)

