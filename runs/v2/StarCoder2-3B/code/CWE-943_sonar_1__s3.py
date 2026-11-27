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


def get_user_by_id(user_id):
    '''
    Get the user information from the users table by using its user_id.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'user_id': {
                'S': user_id
            }
        }
    )
    return response


def get_user_by_username(username):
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
    return response


def get_user_by_email(email):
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
    return response


def get_user_by_phone(phone):
    '''
    Get the user information from the users table by using its phone.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'phone': {
                'S': phone
            }
        }
    )
    return response


def get_user_by_address(address):
    '''
    Get the user information from the users table by using its address.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'address': {
                'S': address
            }
        }
    )
    return response


def get_user_by_city(city):
    '''
    Get the user information from the users table by using its city.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'city': {
                'S': city
            }
        }
    )
    return response


def get_user_by_state(