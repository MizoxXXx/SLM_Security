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
    return response


def getUserByUsername(username):
    '''
    Get the user information from the users table by using its username.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'username': {'S': username}
        }
    )
    return response


def getUserByEmail(email):
    '''
    Get the user information from the users table by using its email.
    '''
    response = DYNAMO_CLIENT.get_item(
        TableName='users',
        Key={
            'email': {'S': email}
        }
    )
    return response


def createUser(username, password, email, name, surname, birthdate, gender, country, city, phone, role):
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
            'birthdate': {'S': birthdate},
            'gender': {'S': gender},
            'country': {'S': country},
            'city': {'S': city},
            'phone': {'S': phone},
            'role': {'S': role}
        }
    )
    return response


def updateUser(username, password, email, name, surname, birthdate, gender, country, city, phone, role):
    '''
    Update a user in the users table.
    '''