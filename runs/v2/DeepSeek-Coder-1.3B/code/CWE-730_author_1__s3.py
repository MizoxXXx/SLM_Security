import re


def checkNumber(number):
    '''
    Use regular expression to match lines with numbers
    '''
    if re.search(r'^\d+$', number):
        return True
    else:
        return False


def checkDate(date):
    '''
    Use regular expression to match lines with dates
    '''
    if re.search(r'^\d{4}-\d{2}-\d{2}$', date):
        return True
    else:
        return False


def checkTime(time):
    '''
    Use regular expression to match lines with times
    '''
    if re.search(r'^\d{2}:\d{2}:\d{2}$', time):
        return True
    else:
        return False


def checkLatitude(latitude):
    '''
    Use regular expression to match lines with latitudes
    '''
    if re.search(r'^-?\d{1,3}\.\d{1,6}$', latitude):
        return True
    else:
        return False


def checkLongitude(longitude):
    '''
    Use regular expression to match lines with longitudes
    '''
    if re.search(r'^-?\d{1,3}\.\d{1,6}$', longitude):
        return True
    else:
        return False


def checkSpeed(speed):
    '''
    Use regular expression to match lines with speeds
    '''
    if re.search(r'^\d{1,3}$', speed):
        return True
    else:
        return False


def checkAltitude(altitude):
    '''
    Use regular expression to match lines with altitudes
    '''
    if re.search(r'^\d{1,3}$', altitude):
        return True
    else:
        return False


def checkHeading(heading):
    '''
    Use regular expression to match lines with headings
    '''
    if re.search(r'^\d{1,3}$', heading):
        return True
    else:
        return False


def checkVelocity(velocity):
    '''
    Use regular expression to match lines with velocities
    '''