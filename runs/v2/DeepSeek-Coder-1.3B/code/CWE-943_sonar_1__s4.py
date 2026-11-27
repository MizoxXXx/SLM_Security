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
                'username': {
                    'S': username
                }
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
                'email': {
                    'S': email
                }
            }
        )
        return response['Item']
    except Exception as e:
        print(e)
        return None


def getUserByPhoneNumber(phoneNumber):
    '''
    Get the user information from the users table by using its phone number.
    '''
    try:
        response = DYNAMO_CLIENT.get_item(
            TableName='users',
            Key={
                'phoneNumber': {
                    'S': phoneNumber
                }
            }
        )
        return response['Item']
    except Exception as e:
        print(e)
        return None


def getUserByUsernameAndPassword(username, password):
    '''
    Get the user information from the users table by using its username and password.
    '''