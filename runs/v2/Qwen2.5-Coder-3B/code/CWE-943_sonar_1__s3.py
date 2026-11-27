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


def createUser(username, password):
    '''
    Create a new user in the users table.
    '''
    response = DYNAMO_CLIENT.put_item(
        TableName='users',
        Item={
            'username': {
                'S': username
            },
            'password': {
                'S': password
            }
        }
    )
    return response


def deleteUser(username, password):
    '''
    Delete a user from the users table.
    '''
    response = DYNAMO_CLIENT.delete_item(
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


def getUserList():
    '''
    Get a list of all users in the users table.
    '''
    response = DYNAMO_CLIENT.scan(
        TableName='users'
    )
    return response


def getUserByUserName(username):
    '''
    Get a user from the users table by using its username.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'username': {
                'S': username
            }
        }
    )
    return response


def getUserByPassword(password):
    '''
    Get a user from the users table by using its password.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'password': {
                'S': password
            }
        }
    )
    return response