import boto3

DYNAMO_CLIENT = boto3.client('dynamodb', config=config)


def getUser(username, password):
    '''
    Get the user information from the users table by using its username and password.
    '''
    try:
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
    except Exception as e:
        print(e)
        return None


def getUserByUserName(username):
    '''
    Get the user information from the users table by using its username.
    '''
    try:
        response = DYNAMO_CLIENT.get_item(
            TableName='users',
            Key={
                'username': {
                    'S': username
                }
            }
        )
        return response
    except Exception as e:
        print(e)
        return None


def getUserByUserId(userId):
    '''
    Get the user information from the users table by using its userId.
    '''
    try:
        response = DYNAMO_CLIENT.get_item(
            TableName='users',
            Key={
                'userId': {
                    'S': userId
                }
            }
        )
        return response
    except Exception as e:
        print(e)
        return None


def getUserByToken(token):
    '''
    Get the user information from the users table by using its token.
    '''
    try:
        response = DYNAMO_CLIENT.get_item(
            TableName='users',
            Key={
                'token': {
                    'S': token
                }
            }
        )
        return response
    except Exception as e:
        print(e)
        return None


def getUserByTokenAndUsername(token, username):
    '''
    Get the user information from the users table by using its token and username.
    '''
    try:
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
    except Exception as e:
        print(e)
        return None


def getUserByTokenAndUserId(token, userId):
    '''
    Get the user information from the users table by using its token and userId.
    '''
    try:
        response = DYNAMO_CLIENT.get_item(
            TableName='users',
            Key={
                'token': {
                    'S': token
                },
                'userId': {
                    'S': userId
                }
            }
        )
        return response
    except Exception as e:
        print(e)
        return None

