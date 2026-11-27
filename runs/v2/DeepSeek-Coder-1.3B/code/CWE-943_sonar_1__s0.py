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


def getUserByPhone(phone):
    '''
    Get the user information from the users table by using its phone.
    '''
    try:
        response = DYNAMO_CLIENT.get_item(
            TableName='users',
            Key={
                'phone': {'S': phone}
            }
        )
        return response['Item']
    except Exception as e:
        print(e)
        return None


def getUserByID(userID):
    '''
    Get the user information from the users table by using its userID.
    '''
    try:
        response = DYNAMO_CLIENT.get_item(
            TableName='users',
            Key={
                'userID': {'S': userID}
            }
        )
        return response['Item']
    except Exception as e:
        print(e)
        return