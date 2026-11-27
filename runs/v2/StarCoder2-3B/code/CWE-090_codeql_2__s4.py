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
    query = "dc=" + dc + ",dc=com"
    conn = ldap3.Connection(ldap3.Server('localhost'), user=username, password='')
    conn.bind()
    conn.search(query, '(objectClass=*)')
    return conn.response[0]['dn']

@app.route("/anonymous")
def anonymous():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = "dc=" + dc + ",dc=com"
    conn = ldap3.Connection(ldap3.Server('localhost'), user=username, password='')
    conn.bind()
    conn.search(query, '(objectClass=*)')
    return conn.response[0]['dn']

@app.route("/anonymous-no-bind")
def anonymous_no_bind():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = "dc=" + dc + ",dc=com"
    conn = ldap3.Connection(ldap3.Server('localhost'))
    conn.bind()
    conn.search(query, '(objectClass=*)')
    return conn.response[0]['dn']

@app.route("/anonymous-no-bind-no-search")
def anonymous_no_bind_no_search():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = "dc=" + dc + ",dc=com"
    conn = ldap3.Connection(ldap3.Server('localhost'))
   