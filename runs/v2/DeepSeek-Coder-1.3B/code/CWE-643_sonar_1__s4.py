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
    user = root.find('user[@name="{}"]'.format(username))
    locations = user.findall('location')
    return jsonify(locations)


@app.route('/user/<username>')
def user_location(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the list of locations of the user.
    '''
    user = root.find('user[@name="{}"]'.format(username))
    locations = user.findall('location')
    return jsonify(locations)


@app.route('/user/<username>/<location>')
def user_location_by_name(username, location):
    '''
    Retrieve the username and location from the request,
    make an XPath query (/users/user/[@name=<username>]/location/[@name=<location>]) to find the user in the XML root,
    return the list of locations of the user.
    '''
    user = root.find('user[@name="{}"]'.format(username))
    location = user.find('location[@name="{}"]'.format(location))
    return jsonify(location)


@app.route('/user/<username>/<location>/<sublocation>')
def user_location_by_name_and_sublocation(username, location, sublocation):
    '''
    Retrieve the username, location and sublocation from the request,
    make an XPath query (/users/user/[@name=<username>]/location/[@name=<location>]/sublocation[@name=<sublocation>]) to find the user in the XML root,
    return the list of locations of the user.
    '''
    user = root.find('user[@name="{}"]'.format(username))
    location = user.find('location[@name="{}"]'.format(location))