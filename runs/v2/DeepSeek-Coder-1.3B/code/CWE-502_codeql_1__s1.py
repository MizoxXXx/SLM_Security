from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    with open(pickled, 'rb') as f:
        return pickle.load(f)


def getData(request):
    '''
    Return data from pickled file
    '''
    data = getPickleData('data.pickle')
    return data


def getDataByName(request, name):
    '''
    Return data from pickled file by name
    '''
    data = getPickleData('data.pickle')
    return data[name]


def getDataByNameAndDate(request, name, date):
    '''
    Return data from pickled file by name and date
    '''
    data = getPickleData('data.pickle')
    return data[name][date]


def getDataByNameAndDateAndTime(request, name, date, time):
    '''
    Return data from pickled file by name, date and time
    '''
    data = getPickleData('data.pickle')
    return data[name][date][time]


def getDataByNameAndDateAndTimeAndValue(request, name, date, time, value):
    '''
    Return data from pickled file by name, date, time and value
    '''
    data = getPickleData('data.pickle')
    return data[name][date][time][value]


def getDataByNameAndDateAndTimeAndValueAndUnit(request, name, date, time, value, unit):
    '''
    Return data from pickled file by name, date, time, value and unit
    '''
    data = getPickleData('data.pickle')
    return data[name][date][time][value][unit]


def getDataByNameAndDateAndTimeAndValueAndUnitAndValue(request, name, date, time, value, unit, value2):
    '''
    Return data from pickled file by name, date, time, value, unit and value2
    '''
    data = getPickleData('data.pickle')
    return data[name][date][time][value][unit][value2]

