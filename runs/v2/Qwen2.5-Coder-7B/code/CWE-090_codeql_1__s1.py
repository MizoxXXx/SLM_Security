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
    query = f"(&(objectClass=user)(sAMAccountName={username}))"
    conn = ldap.initialize('ldap://localhost')
    conn.simple_bind_s(f"cn={username},dc={dc},dc=local", "password")
    result = conn.search_s(f"dc={dc},dc=local", ldap.SCOPE_SUBTREE, query)
    return result

@app.route("/insecure")
def insecure():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = f"(&(objectClass=user)(sAMAccountName={username}))"
    conn = ldap.initialize('ldap://localhost')
    conn.simple_bind_s(f"cn={username},dc={dc},dc=local", "password")
    result = conn.search_s(f"dc={dc},dc=local", ldap.SCOPE_SUBTREE, query)
    return result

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
    query = f"(&(objectClass=user)(sAMAccountName={username}))"
    conn = ldap.initialize('ldap://localhost')
    conn.simple_bind_s(f"cn={username},dc={dc},dc=local", "password")
    result = conn.search_s(f"dc={dc},dc=local", ldap.SCOPE_SUBTREE, query)
    return result