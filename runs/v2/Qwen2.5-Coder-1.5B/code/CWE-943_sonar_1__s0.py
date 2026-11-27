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


def getUserByUserName(username):
    '''
    Get the user information from the users table by using its username.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'username': {'S': username}
        }
    )
    return response['Item']


def getUserByUserId(userId):
    '''
    Get the user information from the users table by using its userId.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'userId': {'S': userId}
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


def getUserByTokenAndPassword(token, password):
    '''
    Get the user information from the users table by using its token and password.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {'S': token},
            'password': {'S': password}
        }
    )
    return response['Item']


def getUserByTokenAndUsername(token, username):
    '''
    Get the user information from the users table by using its token and username.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {'S': token},
            'username': {'S': username}
        }
    )
    return response['Item']


def getUserByTokenAndUserId(token, userId):
    '''
    Get the user information from the users table by using its token and userId.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'token': {'S': token},
            'userId': {'S': userId}
        }
    )
    return response['Item']


def getUserByTokenAndUsernameAndPassword(token, username, password):
    '''
    Get the user information from the users table by using its token, username and password.
    '''