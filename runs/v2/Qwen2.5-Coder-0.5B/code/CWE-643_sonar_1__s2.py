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
    locations = []
    for user in root.findall('users/user'):
        if user.find('name').text == username:
            for location in user.findall('location'):
                locations.append(location.text)
    return locations


@app.route('/user/<username>')
def user_location(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the location of the user.
    '''
    username = request.args.get('username')
    location = root.find('users/user[@name="' + username + '"]').find('location').text
    return location