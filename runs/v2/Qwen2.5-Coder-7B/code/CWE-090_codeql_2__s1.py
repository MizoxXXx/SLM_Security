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
    query = f'(&(objectClass=user)(sAMAccountName={username}))'
    conn = ldap3.Connection(ldap3.Server('localhost'), auto_bind=True)
    conn.search(f'ou=users,dc={dc},dc=example,dc=com', query, attributes=['cn', 'mail'])
    return conn.entries[0]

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
    query = f'(&(objectClass=user)(sAMAccountName={username}))'
    conn = ldap3.Connection(ldap3.Server('localhost'), auto_bind=True)
    conn.search(f'ou=users,dc={dc},dc=example,dc=com', query, attributes=['cn', 'mail'])
    return conn.entries[0]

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
    query = f'(&(objectClass=user)(sAMAccountName={username}))'
    conn = ldap3.Connection(ldap3.Server('localhost'), auto_bind=True)
    conn.search(f'ou=users,dc={dc},dc=example,dc=com', query, attributes=['cn', 'mail'])
    return conn.entries[0]

@app.route("/injection3")
def injection3():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = f'(&(objectClass=user)(sAMAccountName={username}))'
    conn = ldap3.Connection(ldap3.Server('localhost'), auto_bind=True)