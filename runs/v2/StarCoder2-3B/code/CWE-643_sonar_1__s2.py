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
    user = root.find('.//user[@name="' + username + '"]')
    if user is None:
        return 'User not found', 404
    return user.findall('location')


@app.route('/user/location')
def user_location():
    '''
    Retrieve the username and location from the request,
    make an XPath query (/users/user/[@name=<username>]/location[@name=<location>]) to find the user in the XML root,
    return the user.
    '''
    username = request.args.get('username')
    location = request.args.get('location')
    user = root.find('.//user[@name="' + username + '"]/location[@name="' + location + '"]')
    if user is None:
        return 'User not found', 404
    return user.getparent()


@app.route('/location')
def location_users():
    '''
    Retrieve the location from the request,
    make an XPath query (/users/user/location[@name=<location>]) to find the location in the XML root,
    return the list of users of the location.
    '''
    location = request.args.get('location')
    users = root.findall('.//user/location[@name="' + location + '"]')
    if len(users) == 0:
        return 'Location not found', 404
    return users


@app.route('/location/user')
def location_user():
    '''
    Retrieve the location and username from the request,
    make an XPath query (/users/user/location[@name=<location>]/user[@name=<username>]) to find the user in the XML root,
    return the user.
    '''
    location = request.args.get('location')
    username = request.args.get('username')
    user = root.find('.//user/location[@name="' + location + '"]/user[@name="' + username + '"]')
    if user is None:
        return 'User not found', 404
    return user


if __name__ == '__main__':
    app.run(debug=True)