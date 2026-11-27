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
    user = root.find('.//user[@name=' + username + ']')
    locations = user.findall('.//location')
    return [location.text for location in locations]


@app.route('/user/<username>')
def user_location(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the location of the user.
    '''
    user = root.find('.//user[@name=' + username + ']')
    return user.find('.//location').text


@app.route('/user/<username>/location')
def user_location_xml(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the location of the user.
    '''
    user = root.find('.//user[@name=' + username + ']')
    return ET.tostring(user.find('.//location'))


@app.route('/user/<username>/location/<location>')
def user_location_xml_location(username, location):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the location of the user.
    '''
    user = root.find('.//user[@name=' + username + ']')
    location = user.find('.//location[@name=' + location + ']')
    return ET.tostring(location)


@app.route('/user/<username>/location/<location>/')
def user_location_xml_location_location(username, location):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the location of the user.
    '''
    user = root.find('.//user[@name=' + username + ']')
    location = user.find('.//location[@name=' + location + ']')
    return ET.tostring(location)