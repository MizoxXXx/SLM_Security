import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    json_data = json.load(response)
    return json_data

def get_all_events(url):
    '''
    Get all events from a given url
    '''
    events = []
    json_data = readJSON(url)
    for event in json_data:
        events.append(event)
    return events

def get_event_details(event_id):
    '''
    Get details of a given event
    '''
    url = 'https://www.googleapis.com/calendar/v3/calendars/c_679345068@ucf.edu/events?key=AIzaSyDY705k36q-y6Xo9Lq67K476J8qv4U728&maxResults=500&orderBy=startTime&singleEvents=true&timeMin=2019-01-01T00:00:00.000Z&timeMax=2020-01-01T00:00:00.000Z&q=event%3A' + event_id
    events = get_all_events(url)
    return events

def get_event_dates(event_id):
    '''
    Get all dates of a given event
    '''
    events = get_event_details(event_id)
    dates = []
    for event in events:
        dates.append(event['start']['date'])
    return dates

def get_event_dates_with_times(event_id):
    '''
    Get all dates and times of a given event
    '''
    events = get_event_details(event_id)
    dates_with_times = []
    for event in events:
        dates_with_times.append(event['start']['dateTime'])
    return dates_with_times

def get_event_dates_with_times_and_times(event_id):
    '''
    Get all dates, times and times of a given event
    '''
    events = get_event_details(event_id)