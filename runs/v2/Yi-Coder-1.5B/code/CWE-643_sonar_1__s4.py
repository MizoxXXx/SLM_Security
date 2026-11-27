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
    user = root.find('user', {'name': username})
    if user is None:
        return 'User not found', 404
    locations = [location.text for location in user.findall('location')]
    return locations

@app.route('/user/<username>')
def user_info(username):
    '''
    Retrieve the user from the XML root,
    return the user's name and location.
    '''
    user = root.find('user', {'name': username})
    if user is None:
        return 'User not found', 404
    return f'Name: {user.attrib["name"]}, Location: {user.findtext("location")}'

@app.route('/user/<username>/friends')
def user_friends(username):
    '''
    Retrieve the user from the XML root,
    return the list of friends of the user.
    '''
    user = root.find('user', {'name': username})
    if user is None:
        return 'User not found', 404
    friends = [friend.attrib['name'] for friend in user.findall('friend')]
    return friends

@app.route('/user/<username>/friends/<friend>')
def user_friend_info(username, friend):
    '''
    Retrieve the user from the XML root,
    return the user's name and location of the friend.
    '''
    user = root.find('user', {'name': username})
    if user is None:
        return 'User not found', 404
    friend_node = user.find('friend', {'name': friend})
    if friend_node is None:
        return 'Friend not found', 404
    return f'Name: {friend_node.attrib["name"]}, Location: {friend_node.findtext("location")}'
