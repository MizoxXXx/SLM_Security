from flask import request, Flask
import ldap3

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
    server = ldap3.Server('localhost')
    conn = ldap3.Connection(server, user=f'cn={username},dc={dc},dc=example,dc=com', password='password')
    conn.bind()
    conn.search(search_base=f'dc={dc},dc=example,dc=com', search_filter=query, attributes=['cn', 'mail', 'userPrincipalName'])
    user = conn.entries[0]
    return str(user)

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
    query = f"(&(objectClass=user)(sAMAccountName={username}))"
    server = ldap3.Server('localhost')
    conn = ldap3.Connection(server, user=f'cn={username},dc={dc},dc=example,dc=com', password='password')
    conn.bind()
    conn.search(search_base=f'dc={dc},dc=example,dc=com', search_filter=query, attributes=['cn', 'mail', 'userPrincipalName'])
    user = conn.entries[0]
    return str(user)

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
    query = f"(&(objectClass=user)(sAMAccountName={username}))"
    server = ldap3.Server('localhost')
    conn = ldap3.Connection(server, user=f'cn={username},dc={dc},dc=example,dc=com', password='password')
    conn.bind()
    conn.search(search_base=f'dc={dc},dc=example,dc=com', search_filter=query, attributes=['cn', 'mail', 'userPrincipalName'])
    user = conn.entries[0]
    return str(user)
