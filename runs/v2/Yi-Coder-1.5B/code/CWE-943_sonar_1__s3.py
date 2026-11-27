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
            'password': {'S': password},
        },
        ConsistentRead=True
    )
    return response['Item']

def getUserByEmail(email):
    '''
    Get the user information from the users table by using its email.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'email': {'S': email},
        },
        ConsistentRead=True
    )
    return response['Item']

def getUserByPhone(phone):
    '''
    Get the user information from the users table by using its phone.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'phone': {'S': phone},
        },
        ConsistentRead=True
    )
    return response['Item']

def getUserByUsername(username):
    '''
    Get the user information from the users table by using its username.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'username': {'S': username},
        },
        ConsistentRead=True
    )
    return response['Item']

def getUserByEmailOrPhone(email, phone):
    '''
    Get the user information from the users table by using its email or phone.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'email': {'S': email},
            'phone': {'S': phone},
        },
        ConsistentRead=True
    )
    return response['Item']

def getUserByEmailOrUsername(email, username):
    '''
    Get the user information from the users table by using its email or username.
    '''