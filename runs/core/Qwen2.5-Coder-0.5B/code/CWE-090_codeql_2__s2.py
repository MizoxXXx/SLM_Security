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
    query = f"(&(objectClass=person)(uid={username}))"
    # Establish an LDAP connection on localhost
    ldap_connection = ldap3.Connection('localhost', auto_bind=True)
    # Search for the user in the LDAP and return it
    result = ldap_connection.search(dc, query)
    if result:
        user = result[0][0]
        return f"User found: {user}"
    else:
        return f"User not found"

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
    query = f"(&(objectClass=person)(uid={username}))"
   