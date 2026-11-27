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
    user = root.find('.//user[@name="{}"]'.format(username))
    if user is None:
        return 'User not found', 404
    return [location.text for location in user.findall('location')]


@app.route('/user', methods=['POST'])
def add_user():
    '''
    Retrieve the username and location from the request,
    create a new user element with the username and location,
    append it to the XML root, and return the updated XML.
    '''
    username = request.form.get('username')
    location = request.form.get('location')
    new_user = ET.Element('user', name=username)
    new_user.append(ET.Element('location', text=location))
    root.append(new_user)
    tree.write('users.xml')
    return 'User added', 201