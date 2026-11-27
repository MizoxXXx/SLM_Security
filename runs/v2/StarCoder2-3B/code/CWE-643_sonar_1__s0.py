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
    user_location = root.findall('user[@name="' + username + '"]/location')
    return jsonify(user_location)


@app.route('/user/location')
def user_location():
    '''
    Retrieve the username and location from the request,
    make an XPath query (/users/user/[@name=<username>]/location[@name=<location>]) to find the user in the XML root,
    return the user.
    '''
    username = request.args.get('username')
    location = request.args.get('location')
    user_location = root.findall('user[@name="' + username + '"]/location[@name="' + location + '"]')
    return jsonify(user_location)


@app.route('/location')
def location_users():
    '''
    Retrieve the location from the request,
    make an XPath query (/users/user/location[@name=<location>]) to find the users in the XML root,
    return the list of users.
    '''
    location = request.args.get('location')
    user_location = root.findall('user/location[@name="' + location + '"]')
    return jsonify(user_location)


@app.route('/location/user')
def location_user():
    '''
    Retrieve the location and username from the request,
    make an XPath query (/users/user/location[@name=<location>]/user[@name=<username>]) to find the user in the XML root,
    return the user.
    '''
    location = request.args.get('location')
    username = request.args.get('username')
    user_location = root.findall('user/location[@name="' + location + '"]/user[@name="' + username + '"]')
    return jsonify(user_location)


@app.route('/location/user/location')
def location_user_location():
    '''
    Retrieve the location, username and location from the request,
    make an XPath query (/users/user/location[@name=<location>]/user[@name=<username>]/location[@name=<location>]) to find the user in the XML root,
    return the user.
    '''
    location = request.args.get('location')
    username = request.args.get('username')