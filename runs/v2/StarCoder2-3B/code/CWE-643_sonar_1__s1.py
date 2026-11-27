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
    if user is None:
        return 'User not found', 404
    return jsonify(user.findall('location'))


@app.route('/user', methods=['POST'])
def add_user():
    '''
    Add a new user to the XML root,
    return the new user.
    '''
    username = request.form['username']
    user = root.find('user[@name="{}"]'.format(username))
    if user is not None:
        return 'User already exists', 409
    user = ET.SubElement(root, 'user')
    user.set('name', username)
    location = ET.SubElement(user, 'location')
    location.text = request.form['location']
    tree.write('users.xml')
    return jsonify(user)


@app.route('/user', methods=['DELETE'])
def delete_user():
    '''
    Delete the user from the XML root,
    return the deleted user.
    '''
    username = request.args.get('username')
    user = root.find('user[@name="{}"]'.format(username))
    if user is None:
        return 'User not found', 404
    root.remove(user)
    tree.write('users.xml')
    return jsonify(user)


@app.route('/user', methods=['PUT'])
def update_user():
    '''
    Update the user in the XML root,
    return the updated user.
    '''
    username = request.args.get('username')
    user = root.find('user[@name="{}"]'.format(username))
    if user is None:
        return 'User not found', 404
    user.set('name', request.form['username'])
    location = user.find('location')
    if location is not None:
        location.text = request.form['location']
    else:
        location = ET.SubElement(user, 'location')
        location.text = request.form['location']
    tree.write('users.xml')
    return jsonify(user)


if __name__ == '__main__':
    app.run(debug=True)