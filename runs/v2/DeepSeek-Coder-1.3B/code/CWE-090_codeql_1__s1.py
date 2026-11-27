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
    ldap_query = '(&(objectClass=user)(objectCategory=person)(objectSid=%s))' % username
    ldap_conn = ldap.initialize('ldap://localhost:389')
    ldap_conn.simple_bind_s('cn=admin,dc=example,dc=com', 'password')
    ldap_result = ldap_conn.search_s('dc=example,dc=com', ldap_query, ldap.SCOPE_SUBTREE)
    return ldap_result

@app.route("/advanced")
def advanced():
    '''
    Get the Domain Component (dc),
    username, and password from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    password = request.args.get('password')
    ldap_query = '(&(objectClass=user)(objectCategory=person)(objectSid=%s))' % username
    ldap_conn = ldap.initialize('ldap://localhost:389')
    ldap_conn.simple_bind_s('cn=admin,dc=example,dc=com', password)
    ldap_result = ldap_conn.search_s('dc=example,dc=com', ldap_query, ldap.SCOPE_SUBTREE)
    return ldap_result

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080, debug=True)