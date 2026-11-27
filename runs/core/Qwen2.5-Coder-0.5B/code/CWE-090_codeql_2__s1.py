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

    # Create an LDAP query with the Domain Component (dc) and username
    query = f"(&(objectClass=person)(uid={username})(dc={dc}))"

    # Establish an LDAP connection on localhost
    ldap_server = ldap3.Server('localhost')
    connection = ldap3.Connection(ldap_server, auto_bind=True)

    # Search for the user in the LDAP
    connection.search('dc=example,dc=com', query, attributes=['cn'])

    # Return the user's name
    return connection.entries[0].cn.value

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
    query