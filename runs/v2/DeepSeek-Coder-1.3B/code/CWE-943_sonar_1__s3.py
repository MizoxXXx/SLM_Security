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
    return response


def getUserByUsername(username):
    '''
    Get the user information from the users table by using its username.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'username': {'S': username}
        }
    )
    return response


def getUserByEmail(email):
    '''
    Get the user information from the users table by using its email.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'email': {'S': email}
        }
    )
    return response


def getUserByPhone(phone):
    '''
    Get the user information from the users table by using its phone.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'phone': {'S': phone}
        }
    )
    return response


def getUserByUsernameAndPassword(username, password):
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
    return response


def getUserByEmailAndPassword(email, password):
    '''
    Get the user information from the users table by using its email and password.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'email': {'S': email},
            'password': {'S': password}
        }
    )
    return response

