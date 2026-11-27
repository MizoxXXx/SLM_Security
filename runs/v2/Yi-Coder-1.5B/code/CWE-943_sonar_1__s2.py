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

def getUserByEmail(email):
    '''
    Get the user information from the users table by using its email.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'email': {
                'S': email
            }
        }
    )
    return response['Item']

def getUserByPhoneNumber(phone_number):
    '''
    Get the user information from the users table by using its phone number.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'phone_number': {
                'S': phone_number
            }
        }
    )
    return response['Item']

def getUserByID(user_id):
    '''
    Get the user information from the users table by using its ID.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'user_id': {
                'N': user_id
            }
        }
    )
    return response['Item']

def getUserByEmailOrPhoneNumber(email, phone_number):
    '''
    Get the user information from the users table by using its email or phone number.
    '''