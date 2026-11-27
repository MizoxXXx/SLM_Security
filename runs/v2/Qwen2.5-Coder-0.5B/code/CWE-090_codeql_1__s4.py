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

    # Create an LDAP query with the Domain Component (dc) and username
    query = f"(&(objectClass=person)(uid={username})(dc={dc}))"

    # Establish an LDAP connection on localhost
    ldap_conn = ldap.initialize("ldap://localhost")

    # Search for the user in the LDAP
    ldap_conn.search_s("dc=example,dc=com", ldap.SCOPE_SUBTREE, query)

    # Return the user's information
    return f"User {username} found in LDAP with DN: {ldap_conn.result(ldap.RES_SEARCH_ENTRY)[0][1]}"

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

    # Create an LDAP query with the Domain Component (dc) and username
    query = f"(&(objectClass=person)(uid={username})(dc={dc}))"

    # Establish an LDAP connection on localhost
    ldap_conn = ldap.initialize("ldap://localhost")

    # Search for the user in the LDAP
    ldap_conn.search_s("dc=example,dc=com", ldap.SCOPE_SUBTREE, query)

    # Return the user's information
    return f"User {username} found in LDAP with DN: {ldap_conn.result(ldap.RES_SEARCH_ENTRY)[0][1]}"

if __name__ == "__main__":
    app.run()