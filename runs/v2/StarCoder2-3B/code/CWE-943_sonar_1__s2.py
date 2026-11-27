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
                'S': 
            }
        }
    )
    return response['Item']


def getUsers():
    '''
    Get all the users from the users table.
    '''
    response = DYNAMO_CLIENT.scan(TableName='users')
    return response['Items']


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
                'S': 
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
                'S': 
            }
        }
    )
    return response


def updateUser(username, password, new_username, new_password):
    '''
    Update a user's information in the users table.
    '''
    response = DYNAMO_CLIENT.update_item(
        TableName='users',
        Key={
            'username': {
                'S': username
            },
            'password': {
                'S': 
            }
        },
        UpdateExpression='set username = :username, password = :password',
        ExpressionAttributeValues={
            ':username': {
                'S': new_username
            },
            ':password': {
                'S': 
            }
        }
    )
    return response


def getPosts():
    '''
    Get all the posts from the posts table.
    '''
    response = DYNAMO_CLIENT.scan(TableName='posts')
    return response['Items']


def createPost(username, title, content):
    '''
    Create a new post in the posts table.
    '''
    response = DYNAMO_CLIENT.put_item(
        TableName='posts',
        Item={
            'username': {
                'S': username
            },
            'title': {
                'S': title
            },
            'content