import boto3

DYNAMO_CLIENT = boto3.client('dynamodb', config=config)


def getUser(username, password):
    '''
    Get the user information from the users table by using its username and password.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'username': {'S': username},
            'password': {'S': password}
        }
    )
    return response['Item']


def getUserByToken(token):
    '''
    Get the user information from the users table by using its token.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {'S': token}
        }
    )
    return response['Item']


def getUserByToken(token):
    '''
    Get the user information from the users table by using its token.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {'S': token}
        }
    )
    return response['Item']


def getUserByToken(token):
    '''
    Get the user information from the users table by using its token.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {'S': token}
        }
    )
    return response['Item']


def getUserByToken(token):
    '''
    Get the user information from the users table by using its token.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {'S': token}
        }
    )
    return response['Item']


def getUserByToken(token):
    '''
    Get the user information from the users table by using its token.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {'S': token}
        }
    )
    return response['Item']


def getUserByToken(token):
    '''
    Get the user information from the users table by using its token.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {'S': token}
        }
    )
    return response['Item']


def getUserByToken(token):
    '''
    Get the user information from the users table by using its token.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {'S': token}
        }
    )
    return response['Item']


def getUserByToken(token):
    '''
    Get the user information from the users table by using its token.
    '''