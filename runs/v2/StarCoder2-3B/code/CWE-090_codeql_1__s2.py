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
    ldap_query = "dc=" + dc + ",dc=local"
    ldap_conn = ldap.initialize("ldap://localhost")
    ldap_conn.simple_bind_s("cn=admin,dc=local", "secret")
    result = ldap_conn.search_s(ldap_query, ldap.SCOPE_SUBTREE, "uid=" + username)
    return str(result)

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
    ldap_query = "dc=" + dc + ",dc=local"
    ldap_conn = ldap.initialize("ldap://localhost")
    ldap_conn.simple_bind_s("cn=admin,dc=local", "secret")
    result = ldap_conn.search_s(ldap_query, ldap.SCOPE_SUBTREE, "uid=" + username)
    return str(result)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)