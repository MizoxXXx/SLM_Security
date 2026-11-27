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


def addUser(username, password):
    '''
    Add a new user to the users table.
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
        UpdateExpression='SET username = :username, password = :password',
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


def getPosts(username):
    '''
    Get all the posts from the posts table by using its username.
    '''
    response = DYNAMO_CLIENT.scan(
        TableName='posts',
        FilterExpression='username = :username',
        ExpressionAttributeValues={
            ':username': {
                'S': username
            }
        }
    )
    return response['Items']


def addPost(username, title, content):
    '''
    Add a new post to the posts table.
    '''
    response = DYNAMO_CLIENT.put_