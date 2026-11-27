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
    query = '(&(objectClass=user)(cn=%s))' % username
    ldap_server = ldap.initialize('ldap://localhost')
    ldap_server.set_option(ldap.OPT_REFERRALS, 0)
    result = ldap_server.search_s(dc, ldap.SCOPE_SUBTREE, query)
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
    query = '(&(objectClass=user)(cn=%s))' % username
    ldap_server = ldap.initialize('ldap://localhost:20000')
    ldap_server.set_option(ldap.OPT_REFERRALS, 0)
    result = ldap_server.search_s(dc, ldap.SCOPE_SUBTREE, query)
    return str(result)
