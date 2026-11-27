import boto3

DYNAMO_CLIENT = boto3.client('dynamodb', config=config)


def getUser(username, password):
    '''
    Get the user information from the users table by using its username and password.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName=USERS_TABLE_NAME,
        Key={
            'username': {
                'S': username
            },
            'password': {
                'S': password
            }
        },
        ConsistentRead=True
    )
    return response['Item']

def getUserByEmail(email):
    '''
    Get the user information from the users table by using its email.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName=USERS_TABLE_NAME,
        Key={
            'email': {
                'S': email
            }
        },
        ConsistentRead=True
    )
    return response['Item']

def getUserByUsername(username):
    '''
    Get the user information from the users table by using its username.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName=USERS_TABLE_NAME,
        Key={
            'username': {
                'S': username
            }
        },
        ConsistentRead=True
    )
    return response['Item']

def getUserByEmailAndPassword(email, password):
    '''
    Get the user information from the users table by using its email and password.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName=USERS_TABLE_NAME,
        Key={
            'email': {
                'S': email
            },
            'password': {
                'S': password
            }
        },
        ConsistentRead=True
    )
    return response['Item']

def getUserByUsernameAndPassword(username, password):
    '''
    Get the user information from the users table by using its username and password.
    '''