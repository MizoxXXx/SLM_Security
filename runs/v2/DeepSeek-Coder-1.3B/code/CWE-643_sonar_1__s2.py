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
    user = root.find(f'.//user[@name="{username}"]')
    locations = [location.text for location in user.findall('location')]
    return jsonify(locations)


@app.route('/user/<username>/location', methods=['POST'])
def add_location(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    add the new location to the list of locations.
    '''
    location = request.args.get('location')
    user = root.find(f'.//user[@name="{username}"]')
    locations = [location.text for location in user.findall('location')]
    locations.append(location)
    user.find('location').text = ','.join(locations)
    tree.write('users.xml')
    return jsonify({'message': 'Location added successfully'})


@app.route('/user/<username>/location', methods=['DELETE'])
def delete_location(username):
    '''
    Retrieve the username from the request,
    make an XPath query (/users/user/[@name=<username>]/location) to find the user in the XML root,
    delete the location from the list of locations.
    '''
    location = request.args.get('location')
    user = root.find(f'.//user[@name="{username}"]')
    locations = [location.text for location in user.findall('location')]
    locations.remove(location)
    user.find('location').text = ','.join(locations)
    tree.write('users.xml')
    return jsonify({'message': 'Location deleted successfully'})


if __name__ == '__main__':
    app.run(debug=True)