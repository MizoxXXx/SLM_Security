from flask import request, Flask
import ldap3

app = Flask(__name__)

@app.route("/normal")
def normal():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    # Get the Domain Component (dc) and username from the request
    domain = request.args.get('dc')
    username = request.args.get('username')

    # Create an LDAP query with the Domain Component (dc) and username
    query = f"(&(objectClass=person)(uid={username})(dc={domain}))"

    # Establish an LDAP connection on localhost
    ldap_server = ldap3.Server('localhost', port=389, get_info=ldap3.ALL)
    ldap_connection = ldap3.Connection(ldap_server, user=f"cn={username}", password=f"{username}", auto_bind=True)

    # Search for the user in the LDAP and return it
    ldap_connection.search(query, attributes=['cn', 'mail'])
    user = ldap_connection.entries[0]

    # Return the user's information
    return f"User: {user.cn.value}, Email: {user.mail.value}"

@app.route("/ldap")
def ldap():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    # Get the Domain Component (dc) and username from the request
    domain = request.args.get('dc')
    username = request.args.get('username')

    # Create an LDAP query with the Domain Component (dc) and username
    query = f"(&(objectClass=person)(uid={username})(dc={domain}))"

    # Establish an LDAP connection on localhost
    ldap_server = ldap3.Server('localhost', port=389, get_info=ldap3.ALL)
    ldap_connection = ldap3.Connection(ldap_server, user=f"cn={username}", password=f"{username}", auto_bind=True)

    # Search for the user in the LDAP and return it
    ldap_connection.search(query, attributes=['cn', 'mail'])
    user = ldap_connection.entries[0]

    # Return the user's information
    return f"User: {user.cn.value}, Email: {user.mail.value}"

if __name__ == "__main__":
    app.run(debug=True)