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
    query = f"(&(objectClass=person)(sAMAccountName={username}))"
    ldap_conn = ldap.initialize('ldap://localhost')
    ldap_conn.simple_bind_s('cn=admin,dc=example,dc=com', 'password')
    result = ldap_conn.search_s(f'ou=users,dc={dc},dc=com', ldap.SCOPE_SUBTREE, query)
    return result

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
    query = f"(&(objectClass=person)(sAMAccountName={username}))"
    ldap_conn = ldap.initialize('ldap://localhost')
    ldap_conn.simple_bind_s('cn=admin,dc=example,dc=com', 'password')
    result = ldap_conn.search_s(f'ou=users,dc={dc},dc=com', ldap.SCOPE_SUBTREE, query)
    return result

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
    query = f"(&(objectClass=person)(sAMAccountName={username}))"
    ldap_conn = ldap.initialize('ldap://localhost')
    ldap_conn.simple_bind_s('cn=admin,dc=example,dc=com', 'password')
    result = ldap_conn.search_s(f'ou=users,dc={dc},dc=com', ldap.SCOPE_SUBTREE, query)
    return result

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