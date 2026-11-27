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
    dc = request.args.get("dc")
    username = request.args.get("username")
    query = "(&(objectClass=person)(uid={}))".format(username)
    conn = ldap.initialize("ldap://localhost")
    conn.simple_bind_s("cn=admin,dc={}".format(dc), "admin")
    result = conn.search_s("dc={}".format(dc), ldap.SCOPE_SUBTREE, query)
    return result

@app.route("/injection")
def injection():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get("dc")
    username = request.args.get("username")
    query = "(&(objectClass=person)(uid={}))".format(username)
    conn = ldap.initialize("ldap://localhost")
    conn.simple_bind_s("cn=admin,dc={}".format(dc), "admin")
    result = conn.search_s("dc={}".format(dc), ldap.SCOPE_SUBTREE, query)
    return result

@app.route("/injection2")
def injection2():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get("dc")
    username = request.args.get("username")
    query = "(&(objectClass=person)(uid={}))".format(username)
    conn = ldap.initialize("ldap://localhost")
    conn.simple_bind_s("cn=admin,dc={}".format(dc), "admin")
    result = conn.search_s("dc={}".format(dc), ldap.SCOPE_SUBTREE, query)
    return result