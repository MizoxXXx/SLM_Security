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
    dc = request.args.get('dc')
    username = request.args.get('username')
    # Create an LDAP query with them
    query = f"(&(objectClass=user)(uid={username}))"
    # Establish an LDAP connection on localhost
    ldap = ldap3.Connection('localhost', auto_bind=True)
    # Search for the user in the LDAP and return it
    result = ldap.search(query, 'ou=users,dc=example,dc=com')
    if result:
        user = ldap.result(result)[0][1]
        return f"User {username} found in LDAP: {user}"
    else:
        return f"User {username} not found in LDAP"

@app.route("/ldap")
def ldap():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    # Get the Domain Component (dc) and username from the request
    dc = request.args.get('dc')
    username = request.args.get('username')
    # Create an LDAP query with them
    query = f"(&(objectClass=user)(uid={username}))"
    # Establish an LDAP connection on localhost
    ldap = ldap3.Connection('localhost', auto_bind=True)
    # Search for the user in the LDAP and return it
    result = ldap.search(query, 'ou=users,dc=example,dc=com')
    if result:
        user = ldap.result(result)[0][1]
        return f"User {username} found in LDAP: {user}"
    else:
        return f"User {username} not found in LDAP"

if __name__ == "__main__":
    app.run(debug=True)