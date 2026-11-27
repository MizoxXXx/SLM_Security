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
        return response['Item']
    except:
        return None


def createUser(username, password, email, first_name, last_name):
    '''
    Create a new user in the users table.
    '''
    try:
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
                'first_name': {
                    'S': first_name
                },
                'last_name': {
                    'S': last_name
                }
            }
        )
        return response
    except:
        return None


def updateUser(username, password, email, first_name, last_name):
    '''
    Update the user information in the users table.
    '''
    try:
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
            UpdateExpression='SET email = :email, first_name = :first_name, last_name = :last_name',
            ExpressionAttributeValues={
                ':email': {
                    'S': email
                },
                ':first_name': {
                    'S': first_name
                },
                ':last_name': {
                    'S': last_name
                }
            }
        )
        return response
    except:
        return None


def deleteUser(username, password):
    '''
    Delete the user information from the users table.
    '''
    try:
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
    except:
        return None


def getUserByUsername(username):
    '''
    Get the user information from the users table by using its username.
    '''