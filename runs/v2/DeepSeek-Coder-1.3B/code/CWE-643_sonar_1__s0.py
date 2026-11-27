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
    for user in root.findall('user'):
        if user.get('name') == username:
            locations = user.findall('location')
            break
    return jsonify(locations)


@app.route('/user/<username>')
def user_location(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    return the list of locations of the user.
    '''
    locations = []
    for user in root.findall('user'):
        if user.get('name') == username:
            locations = user.findall('location')
            break
    return jsonify(locations)


@app.route('/user/<username>/<location>')
def user_location_specific(username, location):
    '''
    Retrieve the username and location from the request,
    make an XPath query (/users/user/[@name=<username>]/location/[@name=<location>]) to find the user in the XML root,
    return the list of locations of the user.
    '''
    locations = []
    for user in root.findall('user'):
        if user.get('name') == username:
            for loc in user.findall('location'):
                if loc.get('name') == location:
                    locations.append(loc.text)
                    break
            break
    return jsonify(locations)


if __name__ == '__main__':
    app.run(debug=True)