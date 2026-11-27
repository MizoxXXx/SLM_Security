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
    user_list = []
    for user in root.findall('user'):
        if user.attrib['name'] == username:
            user_list.append(user.find('location').text)
    return user_list

@app.route('/user/<username>')
def user_location(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the location of the user.
    '''
    user_list = []
    for user in root.findall('user'):
        if user.attrib['name'] == username:
            user_list.append(user.find('location').text)
    return user_list

@app.route('/user/<username>/location')
def user_location_single(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the location of the user.
    '''
    user_list = []
    for user in root.findall('user'):
        if user.attrib['name'] == username:
            user_list.append(user.find('location').text)
    return user_list

@app.route('/user/<username>/location/<location>')
def user_location_single_location(username, location):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location/[@name=<location>]) to find the user in the XML root,
    return the location of the user.
    '''
    user_list = []
    for user in root.findall('user'):
        if user.attrib['name'] == username:
            user_list.append(user.find('location').find('name').text)
    return user_list
