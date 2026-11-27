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
    locations = [location.text for location in user.findall('location')]
    return locations

@app.route('/user/<username>')
def user_location(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the list of locations of the user.
    '''
    user = root.find('user', attrib={'name': username})
    if user is None:
        return 'User not found', 404
    return user.find('location').text

@app.route('/user/<username>/location')
def user_location_by_name(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the list of locations of the user.
    '''
    user = root.find('user', attrib={'name': username})
    if user is None:
        return 'User not found', 404
    return user.find('location').text

@app.route('/user/<username>/location/<location>')
def user_location_by_name_and_location(username, location):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location/[@name=<location>]) to find the user in the XML root,
    return the list of locations of the user.
    '''
    user = root.find('user', attrib={'name': username})
    if user is None:
        return 'User not found', 404
    return user.find('location', attrib={'name': location}).text
