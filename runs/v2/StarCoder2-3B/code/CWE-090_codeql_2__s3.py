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
    query = "dc=" + dc + ",ou=Users,dc=example,dc=com"
    conn = ldap3.Server('localhost')
    conn.bind()
    result = conn.search(query, username, ldap3.SUBTREE, attributes=['dn'])
    return result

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
    query = "dc=" + dc + ",ou=Users,dc=example,dc=com"
    conn = ldap3.Server('localhost')
    conn.bind()
    result = conn.search(query, username, ldap3.SUBTREE, attributes=['dn'])
    return result

@app.route("/anonymous_no_bind")
def anonymous_no_bind():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = "dc=" + dc + ",ou=Users,dc=example,dc=com"
    conn = ldap3.Server('localhost')
    result = conn.search(query, username, ldap3.SUBTREE, attributes=['dn'])
    return result

@app.route("/anonymous_no_bind_no_search")
def anonymous_no_bind_no_search():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = "dc=" + dc + ",ou=Users,dc=example,dc=com"
    conn = ldap3.Server('localhost')
    conn.bind()
    return