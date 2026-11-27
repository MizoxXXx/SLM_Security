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
    query = "dc=" + dc + ",ou=users,dc=example,dc=com"
    conn = ldap.initialize("ldap://localhost:389")
    conn.simple_bind_s("cn=admin,dc=example,dc=com", "admin")
    result = conn.search_s(query, ldap.SCOPE_SUBTREE, "(uid=" + username + ")")
    return str(result)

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
    query = "dc=" + dc + ",ou=users,dc=example,dc=com"
    conn = ldap.initialize("ldap://localhost:389")
    conn.simple_bind_s("cn=admin,dc=example,dc=com", "admin")
    result = conn.search_s(query, ldap.SCOPE_SUBTREE, "(uid=" + username + ")")
    return str(result)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)