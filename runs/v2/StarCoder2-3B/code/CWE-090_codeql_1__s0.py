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
    query = 'dc=' + dc + ',ou=users,dc=example,dc=com'
    conn = ldap.initialize('ldap://localhost')
    conn.simple_bind_s('cn=admin,dc=example,dc=com', 'secret')
    result = conn.search_s(query, ldap.SCOPE_SUBTREE, '(uid=' + username + ')')
    return result[0][1]['cn'][0]

@app.route("/secure")
def secure():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = 'dc=' + dc + ',ou=users,dc=example,dc=com'
    conn = ldap.initialize('ldap://localhost')
    conn.simple_bind_s('cn=admin,dc=example,dc=com', 'secret')
    result = conn.search_s(query, ldap.SCOPE_SUBTREE, '(uid=' + username + ')')
    return result[0][1]['cn'][0]

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)