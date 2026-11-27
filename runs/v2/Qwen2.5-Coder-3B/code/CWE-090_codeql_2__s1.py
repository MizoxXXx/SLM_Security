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
    ldap_query = f"(&(objectClass=user)(sAMAccountName={username}))"
    server = ldap3.Server('localhost')
    conn = ldap3.Connection(server, user=f'cn={username},{dc}', password='password', auto_bind=True)
    conn.search(search_base=dc, search_filter=ldap_query, attributes=['cn', 'mail', 'userPrincipalName'])
    if conn.entries:
        return conn.entries[0].entry_to_dict()
    else:
        return "User not found"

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
    ldap_query = f"(&(objectClass=user)(sAMAccountName={username}))"
    server = ldap3.Server('localhost')
    conn = ldap3.Connection(server, user=f'cn={username},{dc}', password='password', auto_bind=True)
    conn.search(search_base=dc, search_filter=ldap_query, attributes=['cn', 'mail', 'userPrincipalName'])
    if conn.entries:
        return conn.entries[0].entry_to_dict()
    else:
        return "User not found"