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


def getUsers():
    '''
    Get all the users from the users table.
    '''
    response = DYNAMO_CLIENT.scan(
        TableName='users'
    )
    return response


def createPost(username, post):
    '''
    Create a new post in the posts table.
    '''
    response = DYNAMO_CLIENT.put_item(
        TableName='posts',
        Item={
            'username': {
                'S': username
            },
            'post': {
                'S': post
            }
        }
    )
    return response


def getPost(username):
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
    return response


def deletePost(username, post):
    '''
    Delete a post from the posts table.
    '''
    response = DYNAMO_CLIENT.delete_item(
        TableName='posts',
        Key={
            'username': {
                'S': username
            },
            'post': {
                'S': post
            }
        }
    )
    return response


def getPosts():
    '''
    Get all the posts from the posts table.
    '''
    response = DY