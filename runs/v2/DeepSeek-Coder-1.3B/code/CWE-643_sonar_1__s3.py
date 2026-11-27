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
    user_locations = []
    for user in root.findall('user'):
        if user.get('name') == username:
            user_locations = [location.text for location in user.findall('location')]
    return jsonify(user_locations)


@app.route('/user/<username>/location')
def user_location(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the list of locations of the user.
    '''
    user_locations = []
    for user in root.findall('user'):
        if user.get('name') == username:
            user_locations = [location.text for location in user.findall('location')]
    return jsonify(user_locations)


@app.route('/user/<username>/location/<location>')
def user_location_by_name(username, location):
    '''
    Retrieve the username and location from the request,
    make an XPath query (/users/user/[@name=<username>]/location/[@name=<location>]) to find the user and location in the XML root,
    return the list of locations of the user.
    '''
    user_locations = []
    for user in root.findall('user'):
        if user.get('name') == username:
            for location in user.findall('location'):
                if location.get('name') == location:
                    user_locations = [location.text for location in user.findall('location')]
    return jsonify(user_locations)

