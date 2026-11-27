import random


def getSessionID():
    '''
    Return a random and unique session ID.
    '''
    return str(random.randint(0, 1000000000))


def get_user_agent():
    '''
    Return a random user agent.
    '''
    return random.choice(USER_AGENTS)


def get_headers():
    '''
    Return a dictionary of headers.
    '''