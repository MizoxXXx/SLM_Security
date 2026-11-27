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
    user = root.find('user[@name="' + username + '"]')
    if user is None:
        return 'User not found'
    else:
        locations = []
        for location in user:
            locations.append(location.text)
        return locations


@app.route('/user/location')
def user_location():
    '''
    Retrieve the username and location from the request,
    make an XPath query (/users/user/[@name=<username>]/location[@name=<location>]) to find the user in the XML root,
    return the user.
    '''
    username = request.args.get('username')
    location = request.args.get('location')
    user = root.find('user[@name="' + username + '"]/location[@name="' + location + '"]')
    if user is None:
        return 'User not found'
    else:
        return user.text


@app.route('/user/location/add')
def add_user_location():
    '''
    Retrieve the username and location from the request,
    make an XPath query (/users/user/[@name=<username>]/location[@name=<location>]) to find the user in the XML root,
    if the user is not found, add the user and location to the XML root,
    else, add the location to the user.
    '''
    username = request.args.get('username')
    location = request.args.get('location')
    user = root.find('user[@name="' + username + '"]')
    if user is None:
        user = ET.SubElement(root, 'user', name=username)
        ET.SubElement(user, 'location', name=location)
    else:
        ET.SubElement(user, 'location', name=location)
    tree.write('users.xml')
    return 'User added'


@app.route('/user/location/remove')
def remove_user_location():
    '''
    Retrieve the username and location from the request,
    make an XPath query (/users/user/[@name=<username>]/location[@name=<location>]) to find the user in the XML root,
    if the user is not found, return 'User not found',
    else, remove the location from the user.
    '''
    username = request.args.get('username')
    location = request