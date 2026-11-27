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
            for location in user.findall('location'):
                user_locations.append(location.text)
    return jsonify(user_locations)


@app.route('/user/location')
def user_location():
    '''
    Retrieve the username and location from the request,
    make an XPath query (/users/user/[@name=<username>]/location[@name=<location>]) to find the user in the XML root,
    return the list of locations of the user.
    '''
    username = request.args.get('username')
    location = request.args.get('location')
    user_location = []
    for user in root.findall('user'):
        if user.get('name') == username:
            for user_location in user.findall('location'):
                if user_location.get('name') == location:
                    return jsonify(user_location.text)
    return jsonify(user_location)


@app.route('/user/location/distance')
def user_location_distance():
    '''
    Retrieve the username and location from the request,
    make an XPath query (/users/user/[@name=<username>]/location[@name=<location>]) to find the user in the XML root,
    return the list of locations of the user.
    '''
    username = request.args.get('username')
    location = request.args.get('location')
    user_location_distance = []
    for user in root.findall('user'):
        if user.get('name') == username:
            for user_location in user.findall('location'):
                if user_location.get('name') == location:
                    return jsonify(user_location.get('distance'))
    return jsonify(user_location_distance)


@app.route('/user/location/distance/max')
def user_location_distance_max():
    '''
    Retrieve the username and location from the request,
    make an XPath query (/users/user/[@name=<username>]/location[@name=<location>]) to find the user in the XML root,
    return the list of locations of the user.
    '''
    username = request.args.get('username')
    location = request.args.get('location')
    user