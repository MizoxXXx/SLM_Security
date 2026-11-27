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
    ldap_query = "dc=" + dc + ",dc=example,dc=com"
    ldap_connection = ldap.initialize("ldap://localhost")
    ldap_connection.protocol_version = ldap.VERSION3
    ldap_connection.simple_bind_s("cn=admin,dc=example,dc=com", "admin")
    result = ldap_connection.search_s(ldap_query, ldap.SCOPE_SUBTREE, "cn=" + username)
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
    ldap_query = "dc=" + dc + ",dc=example,dc=com"
    ldap_connection = ldap.initialize("ldap://localhost")
    ldap_connection.protocol_version = ldap.VERSION3
    ldap_connection.set_option(ldap.OPT_X_TLS_REQUIRE_CERT, ldap.OPT_X_TLS_NEVER)
    ldap_connection.simple_bind_s("cn=admin,dc=example,dc=com", "admin")
    result = ldap_connection.search_s(ldap_query, ldap.SCOPE_SUBTREE, "cn=" + username)
    return str(result)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080, debug=True)