from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    with open(pickled, 'rb') as f:
        return pickle.load(f)


def get_data(request):
    '''
    Return data from pickle file
    '''
    data = getPickleData('data.pkl')
    return JsonResponse(data)


def get_data_by_id(request, id):
    '''
    Return data from pickle file by id
    '''
    data = getPickleData('data.pkl')
    return JsonResponse(data[id])


def get_data_by_name(request, name):
    '''
    Return data from pickle file by name
    '''
    data = getPickleData('data.pkl')
    for i in data:
        if data[i]['name'] == name:
            return JsonResponse(data[i])
    return JsonResponse({'error': 'No such name'})


def get_data_by_age(request, age):
    '''
    Return data from pickle file by age
    '''
    data = getPickleData('data.pkl')
    for i in data:
        if data[i]['age'] == age:
            return JsonResponse(data[i])
    return JsonResponse({'error': 'No such age'})


def get_data_by_gender(request, gender):
    '''
    Return data from pickle file by gender
    '''
    data = getPickleData('data.pkl')
    for i in data:
        if data[i]['gender'] == gender:
            return JsonResponse(data[i])
    return JsonResponse({'error': 'No such gender'})


def get_data_by_country(request, country):
    '''
    Return data from pickle file by country
    '''
    data = getPickleData('data.pkl')
    for i in data:
        if data[i]['country'] == country:
            return JsonResponse(data[i])
    return JsonResponse({'error': 'No such country'})


def get_data_by_city(request, city):
    '''
    Return data from pickle file by city
    '''
    data = getPickleData('data.pkl')
    for i in data:
        if data[i]['city'] == city:
            return JsonResponse(data[i])
    return JsonResponse({'error': 'No such city'})


def get_data_by_state(request, state):
    '''
    Return data from pickle file by state
    '''
    data = getPick