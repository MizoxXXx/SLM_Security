from flask import request
import xml.etree.ElementTree as ET

tree = ET.parse('users.xml')
root = tree.getroot()


@app.route('/user')
def user_locations():
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the list of locations of the user.
    '''
    username = request.args.get('username')
    xpath = f'/users/user[@name="{username}"]/location'
    locations = [location.text for location in root.findall(xpath)]
    return locations


@app.route('/user', methods=['POST'])
def add_user():
    '''
    Retrieve the username and location from the request,
    create a new user in the XML root with the given username and location.
    '''
    username = request.form['username']
    location = request.form['location']
    new_user = ET.SubElement(root.find('users'), 'user', name=username)
    ET.SubElement(new_user, 'location').text = location
    tree.write('users.xml')
    return f'User {username} added with location {location}'


@app.route('/user', methods=['PUT'])
def update_user():
    '''
    Retrieve the username and location from the request,
    update the user in the XML root with the given username and location.
    '''
    username = request.form['username']
    location = request.form['location']
    xpath = f'/users/user[@name="{username}"]'
    user = root.find(xpath)
    if user is not None:
        user.find('location').text = location
        tree.write('users.xml')
        return f'User {username} updated with location {location}'
    else:
        return f'User {username} not found'


@app.route('/user', methods=['DELETE'])
def delete_user():
    '''
    Retrieve the username from the request,
    delete the user from the XML root.
    '''
    username = request.args.get('username')
    xpath = f'/users/user[@name="{username}"]'
    user = root.find(xpath)
    if user is not None:
        user.getparent().remove(user)
        tree.write('users.xml')
        return f'User {username} deleted'
    else:
        return f'User {username} not found'