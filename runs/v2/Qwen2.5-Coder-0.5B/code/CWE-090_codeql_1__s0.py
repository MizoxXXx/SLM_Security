from flask import request, Flask
import ldap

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
    ldap_conn = ldap.initialize("ldap://localhost")
    # Search for the user in the LDAP
    result = ldap_conn.search("", ldap.SCOPE_SUBTREE, query)
    # Return the user if found
    if result:
        user = result[0][1]
        return f"User found: {user}"
    # Return an error message if not found
    else:
        return f"User not found: {username}"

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
    ldap_conn = ldap.initialize("ldap://localhost")
    # Search for the user in the LDAP
    result = ldap_conn.search("", ldap.SCOPE_SUBTREE, query)
    # Return the user if found
    if result:
        user = result[0][1]
        return f"User found: {user}"
    # Return an error message if not found
    else:
        return f"User not found: {username}"

if __name__ == "__main__":
    app.run(debug=True)