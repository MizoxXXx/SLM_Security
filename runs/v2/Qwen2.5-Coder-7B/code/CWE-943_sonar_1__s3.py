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
                'username': {'S': username},
                'password': {'S': password}
            }
        )
        return response['Item']
    except Exception as e:
        print(e)
        return None


def getUserByUsername(username):
    '''
    Get the user information from the users table by using its username.
    '''
    try:
        response = DYNAMO_CLIENT.get_item(
            TableName='users',
            Key={
                'username': {'S': username}
            }
        )
        return response['Item']
    except Exception as e:
        print(e)
        return None


def getUserByEmail(email):
    '''
    Get the user information from the users table by using its email.
    '''
    try:
        response = DYNAMO_CLIENT.get_item(
            TableName='users',
            Key={
                'email': {'S': email}
            }
        )
        return response['Item']
    except Exception as e:
        print(e)
        return None


def createUser(username, password, email):
    '''
    Create a new user in the users table.
    '''
    try:
        response = DYNAMO_CLIENT.put_item(
            TableName='users',
            Item={
                'username': {'S': username},
                'password': {'S': password},
                'email': {'S': email}
            }
        )
        return response
    except Exception as e:
        print(e)
        return None


def updateUser(username, password, email):
    '''
    Update a user in the users table.
    '''
    try:
        response = DYNAMO_CLIENT.update_item(
            TableName='users',
            Key={
                'username': {'S': username}
            },
            UpdateExpression='SET password = :p, email = :e',
            ExpressionAttributeValues={
                ':p': {'S': password},
                ':e': {'S': email}
            }
        )
        return response
    except Exception as e:
        print(e)
        return None


def deleteUser(username):
    '''
    Delete a user from the users table.
    '''
    try:
        response = DYNAMO_CLIENT.delete_item(
            TableName='users',
            Key={
                'username': {'S': username}
            }
        )
        return response
    except Exception as e:
        print(e)
        return None