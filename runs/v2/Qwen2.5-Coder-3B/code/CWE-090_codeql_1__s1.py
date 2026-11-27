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
    ldap_query = f"(&(objectClass=person)(objectCategory=person)(sAMAccountName={username}))"
    ldap_connection = ldap.initialize('ldap://localhost')
    ldap_connection.search_s(f'cn=Users,dc={dc},dc=example,dc=com', ldap.SCOPE_SUBTREE, ldap_query)
    return ldap_connection.response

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
    ldap_query = f"(&(objectClass=person)(objectCategory=person)(sAMAccountName={username}))"
    ldap_connection = ldap.initialize('ldap://localhost')
    ldap_connection.search_s(f'cn=Users,dc={dc},dc=example,dc=com', ldap.SCOPE_SUBTREE, ldap_query)
    return ldap_connection.response

@app.route("/ldap2")
def ldap2():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    ldap_query = f"(&(objectClass=person)(objectCategory=person)(sAMAccountName={username}))"
    ldap_connection = ldap.initialize('ldap://localhost')
    ldap_connection.search_s(f'cn=Users,dc={dc},dc=example,dc=com', ldap.SCOPE_SUBTREE, ldap_query)
    return ldap_connection.response

@app.route("/ldap3")
def ldap3():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    ldap_query = f"(&(objectClass=person)(objectCategory=person)(sAMAccountName={username}))"
    ldap_connection = ldap.initialize('ldap://localhost')
    ldap_connection.search_s