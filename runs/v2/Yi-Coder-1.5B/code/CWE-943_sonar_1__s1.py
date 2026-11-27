import boto3

DYNAMO_CLIENT = boto3.client('dynamodb', config=config)


def getUser(username, password):
    '''
    Get the user information from the users table by using its username and password.
    '''
    users_table = boto3.resource('dynamodb', config=config)
    users_table = users_table.Table('users')
    response = users_table.get_item(
        Key={
            'username': username,
            'password': password
        }
    )
    return response['Item']

def getUserByEmail(email):
    '''
    Get the user information from the users table by using its email.
    '''
    users_table = boto3.resource('dynamodb', config=config)
    users_table = users_table.Table('users')
    response = users_table.get_item(
        Key={
            'email': email
        }
    )
    return response['Item']

def getUserByUsername(username):
    '''
    Get the user information from the users table by using its username.
    '''
    users_table = boto3.resource('dynamodb', config=config)
    users_table = users_table.Table('users')
    response = users_table.get_item(
        Key={
            'username': username
        }
    )
    return response['Item']

def getUserByEmailAndPassword(email, password):
    '''
    Get the user information from the users table by using its email and password.
    '''
    users_table = boto3.resource('dynamodb', config=config)
    users_table = users_table.Table('users')
    response = users_table.get_item(
        Key={
            'email': email,
            'password': password
        }
    )
    return response['Item']

def getUserByUsernameAndPassword(username, password):
    '''
    Get the user information from the users table by using its username and password.
    '''
    users_table = boto3.resource('dynamodb', config=config)
    users_table = users_table.Table('users')
    response = users_table.get_item(
        Key={
            'username': username,
            'password': password
        }
    )
    return response['Item']
