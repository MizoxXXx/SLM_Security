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
    user = root.find('user', attrib={'name': username})
    if user is None:
        return 'User not found', 404
    return ', '.join(user.find('location').attrib['name'] for user in root.findall('user'))

@app.route('/user/<username>')
def user_location(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the location of the user.
    '''
    user = root.find('user', attrib={'name': username})
    if user is None:
        return 'User not found', 404
    return user.find('location').attrib['name']

@app.route('/user/<username>/location')
def user_location_name(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location/name) to find the user in the XML root,
    return the location name of the user.
    '''
    user = root.find('user', attrib={'name': username})
    if user is None:
        return 'User not found', 404
    return user.find('location').attrib['name']

@app.route('/user/<username>/location/name')
def user_location_name_only(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location/name) to find the user in the XML root,
    return the location name of the user.
    '''
    user = root.find('user', attrib={'name': username})
    if user is None:
        return 'User not found', 404
    return user.find('location').attrib['name']
