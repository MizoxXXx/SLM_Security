import boto3

DYNAMO_CLIENT = boto3.client('dynamodb', config=config)


def getUser(username, password):
    '''
    Get the user information from the users table by using its username and password.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'username': {
                'S': username
            },
            'password': {
                'S': password
            }
        }
    )
    return response


def getUserByToken(token):
    '''
    Get the user information from the users table by using its token.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {
                'S': token
            }
        }
    )
    return response


def getUserByTokenAndUsername(token, username):
    '''
    Get the user information from the users table by using its token and username.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {
                'S': token
            },
            'username': {
                'S': username
            }
        }
    )
    return response


def getUserByTokenAndUsernameAndPassword(token, username, password):
    '''
    Get the user information from the users table by using its token, username and password.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {
                'S': token
            },
            'username': {
                'S': username
            },
            'password': {
                'S': password
            }
        }
    )
    return response


def getUserByTokenAndUsernameAndPasswordAndEmail(token, username, password, email):
    '''
    Get the user information from the users table by using its token, username, password and email.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {
                'S': token
            },
            'username': {
                'S': username
            },
            'password': {
                'S': password
            },
            'email': {
                'S': email
            }
        }
    )
    return response


def getUserByTokenAndUsernameAndPasswordAndEmailAndPhone(token, username, password, email, phone):
    '''
    Get the user information from the users table by using its token, username, password, email and phone.
    '''