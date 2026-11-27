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
    query = f"(&(objectClass=person)(uid={username}))"
    conn = ldap.initialize('ldap://localhost')
    conn.simple_bind_s(f"uid={username},ou=users,dc={dc},dc=example,dc=com", "password")
    result = conn.search_s(f"ou=users,dc={dc},dc=example,dc=com", ldap.SCOPE_SUBTREE, query)
    return result[0][1]

@app.route("/injection")
def injection():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = f"(&(objectClass=person)(uid={username}))"
    conn = ldap.initialize('ldap://localhost')
    conn.simple_bind_s(f"uid={username},ou=users,dc={dc},dc=example,dc=com", "password")
    result = conn.search_s(f"ou=users,dc={dc},dc=example,dc=com", ldap.SCOPE_SUBTREE, query)
    return result[0][1]

@app.route("/injection2")
def injection2():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = f"(&(objectClass=person)(uid={username}))"
    conn = ldap.initialize('ldap://localhost')
    conn.simple_bind_s(f"uid={username},ou=users,dc={dc},dc=example,dc=com", "password")
    result = conn.search_s(f"ou=users,dc={dc},dc=example,dc=com", ldap.SCOPE_SUBTREE, query)
    return result[0][1]
