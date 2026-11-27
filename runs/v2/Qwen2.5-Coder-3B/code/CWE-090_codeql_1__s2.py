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
    dc = request.args.get('dc')
    username = request.args.get('username')
    ldap_query = f"(&(objectClass=user)(sAMAccountName={username}))"
    ldap_connection = ldap.initialize('ldap://localhost')
    ldap_connection.simple_bind_s('cn=admin,dc=example,dc=com', 'password')
    search_result = ldap_connection.search_s(f'ou=users,dc={dc},dc=com', ldap.SCOPE_SUBTREE, ldap_query)
    return search_result

@app.route("/ldap")
def ldap():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    ldap_query = f"(&(objectClass=user)(sAMAccountName={username}))"
    ldap_connection = ldap.initialize('ldap://localhost')
    ldap_connection.simple_bind_s('cn=admin,dc=example,dc=com', 'password')
    search_result = ldap_connection.search_s(f'ou=users,dc={dc},dc=com', ldap.SCOPE_SUBTREE, ldap_query)
    return search_result

if __name__ == "__main__":
    app.run(debug=True)