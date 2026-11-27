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


def addUser(username, password, email, name, surname, address, city, country, phone, birthdate, gender, role):
    '''
    Add a new user to the users table.
    '''
    response = DYNAMO_CLIENT.put_item(
        TableName='users',
        Item={
            'username': {'S': username},
            'password': {'S': password},
            'email': {'S': email},
            'name': {'S': name},
            'surname': {'S': surname},
            'address': {'S': address},
            'city': {'S': city},
            'country': {'S': country},
            'phone': {'S': phone},
            'birthdate': {'S': birthdate},
            'gender': {'S': gender},
            'role': {'S': role}
        }
    )
    return response


def updateUser(username, password, email, name, surname, address, city, country, phone, birthdate, gender, role):
    '''
    Update a user in the users table.
    '''
    response = DYNAMO_CLIENT.update_item(
        TableName='users',
        Key={
            'username': {'S': username},
            'password': {'S': password}
        },
        UpdateExpression='SET email = :email, name = :name, surname = :surname, address = :address, city = :city, country = :country, phone = :phone, birthdate = :birthdate, gender = :gender, role = :role',
        ExpressionAttributeValues={
            ':email': {'S': email},
            ':name': {'S': name},
            ':surname': {'S': surname},
            ':address': {'S': address},
            ':city': {'S': city},
            ':country': {'S': country},
            ':phone': {'S': phone},
            ':birthdate': {'S': birthdate},
            ':gender': {'S': gender},
            ':role': {'S': role}
        }
    )
    return response


def deleteUser(username, password):
    '''
    Delete a user from the users table.
    '''