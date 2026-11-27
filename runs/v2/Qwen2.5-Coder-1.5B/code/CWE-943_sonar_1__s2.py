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
    return response['Item']


def getUserByUsername(username):
    '''
    Get the user information from the users table by using its username.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'username': {
                'S': username
            }
        }
    )
    return response['Item']


def getUserByPassword(password):
    '''
    Get the user information from the users table by using its password.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'password': {
                'S': password
            }
        }
    )
    return response['Item']


def createUser(username, password, email, firstname, lastname):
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
            },
            'email': {
                'S': email
            },
            'firstname': {
                'S': firstname
            },
            'lastname': {
                'S': lastname
            }
        }
    )
    return response


def updateUser(username, password, email, firstname, lastname):
    '''
    Update the user information in the users table.
    '''
    response = DYNAMO_CLIENT.update_item(
        TableName='users',
        Key={
            'username': {
                'S': username
            },
            'password': {
                'S': password
            }
        },
        UpdateExpression='SET email = :email, firstname = :firstname, lastname = :lastname',
        ExpressionAttributeValues={
            ':email': {
                'S': email
            },
            ':firstname': {
                'S': firstname
            },
            ':lastname': {
                'S': lastname
            }
        }
    )
    return response


def deleteUser(username, password):
    '''
    Delete the user information from the users table.
    '''