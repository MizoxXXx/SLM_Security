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
        },
        ConsistentRead=True
    )
    return response

def getUserId(username):
    '''
    Get the user id from the users table by using its username.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'username': {
                'S': username
            }
        },
        ConsistentRead=True
    )
    return response

def getUserByEmail(email):
    '''
    Get the user information from the users table by using its email.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'email': {
                'S': email
            }
        },
        ConsistentRead=True
    )
    return response

def getUserByEmailId(email_id):
    '''
    Get the user information from the users table by using its email id.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'email_id': {
                'S': email_id
            }
        },
        ConsistentRead=True
    )
    return response

def getUserByEmailIdAndPassword(email_id, password):
    '''
    Get the user information from the users table by using its email id and password.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'email_id': {
                'S': email_id
            },
            'password': {
                'S': password
            }
        },
        ConsistentRead=True
    )
    return response
