from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    with open(pickled, 'rb') as f:
        data = pickle.load(f)
    return data


def get_data(request):
    '''
    Return data from pickle file
    '''
    data = getPickleData('data/data.pickle')
    return data


def get_data_by_id(request, id):
    '''
    Return data from pickle file by id
    '''
    data = getPickleData('data/data.pickle')
    return data[id]


def get_data_by_name(request, name):
    '''
    Return data from pickle file by name
    '''
    data = getPickleData('data/data.pickle')
    return data[name]


def get_data_by_id_and_name(request, id, name):
    '''
    Return data from pickle file by id and name
    '''
    data = getPickleData('data/data.pickle')
    return data[id][name]


def get_data_by_id_and_name_and_type(request, id, name, type):
    '''
    Return data from pickle file by id, name and type
    '''
    data = getPickleData('data/data.pickle')
    return data[id][name][type]


def get_data_by_id_and_name_and_type_and_subtype(request, id, name, type, subtype):
    '''
    Return data from pickle file by id, name, type and subtype
    '''
    data = getPickleData('data/data.pickle')
    return data[id][name][type][subtype]


def get_data_by_id_and_name_and_type_and_subtype_and_subsubtype(request, id, name, type, subtype, subsubtype):
    '''
    Return data from pickle file by id, name, type, subtype and subsubtype
    '''