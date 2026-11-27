import boto3

DYNAMO_CLIENT = boto3.client('dynamodb', config=config)


def getUser(username, password):
    '''
    Get the user information from the users table by using its username and password.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'username': {'S': username},
            'password': {'S': password}
        }
    )
    return response['Item']


def getAllUsers():
    '''
    Get all users from the users table.
    '''
    response = DYNAMO_CLIENT.scan(
        TableName='users'
    )
    return response['Items']


def createUser(username, password, email, name, surname, phone, address):
    '''
    Create a new user in the users table.
    '''
    response = DYNAMO_CLIENT.put_item(
        TableName='users',
        Item={
            'username': {'S': username},
            'password': {'S': password},
            'email': {'S': email},
            'name': {'S': name},
            'surname': {'S': surname},
            'phone': {'S': phone},
            'address': {'S': address}
        }
    )
    return response


def updateUser(username, password, email, name, surname, phone, address):
    '''
    Update a user in the users table.
    '''
    response = DYNAMO_CLIENT.update_item(
        TableName='users',
        Key={
            'username': {'S': username},
            'password': {'S': password}
        },
        UpdateExpression='set email=:e, name=:n, surname=:s, phone=:p, address=:a',
        ExpressionAttributeValues={
            ':e': {'S': email},
            ':n': {'S': name},
            ':s': {'S': surname},
            ':p': {'S': phone},
            ':a': {'S': address}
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
            'username': {'S': username},
            'password': {'S': password}
        }
    )
    return response