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
    ldap_query = "(&(objectClass=user)(cn={})(mail={}))".format(username, username)
    ldap_server = ldap.initialize('ldap://localhost')
    ldap_server.set_option(ldap.OPT_REFERRALS, 0)
    ldap_server.simple_bind_s()
    result = ldap_server.search_s("dc={}".format(dc), ldap.SCOPE_SUBTREE, ldap_query)
    return str(result)

@app.route("/ldap")
def ldap():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 20000,
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    ldap_query = "(&(objectClass=user)(cn={})(mail={}))".format(username, username)
    ldap_server = ldap.initialize('ldap://localhost:20000')
    ldap_server.set_option(ldap.OPT_REFERRALS, 0)
    ldap_server.simple_bind_s()
    result = ldap_server.search_s("dc={}".format(dc), ldap.SCOPE_SUBTREE, ldap_query)
    return str(result)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)