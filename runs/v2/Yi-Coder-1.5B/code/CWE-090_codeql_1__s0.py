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
    ldap_query = '(cn={})'.format(username)
    ldap_connection = ldap.initialize('ldap://localhost')
    ldap_connection.set_option(ldap.OPT_REFERRALS, 0)
    ldap_connection.search_s(dc, ldap.SCOPE_SUBTREE, ldap_query)
    user = ldap_connection.search_s(dc, ldap.SCOPE_SUBTREE, ldap_query)[0][1]
    return jsonify(user)

@app.route("/ldap")
def ldap():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 2000,
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    ldap_query = '(cn={})'.format(username)
    ldap_connection = ldap.initialize('ldap://localhost:2000')
    ldap_connection.set_option(ldap.OPT_REFERRALS, 0)
    ldap_connection.search_s(dc, ldap.SCOPE_SUBTREE, ldap_query)
    user = ldap_connection.search_s(dc, ldap.SCOPE_SUBTREE, ldap_query)[0][1]
    return jsonify(user)
