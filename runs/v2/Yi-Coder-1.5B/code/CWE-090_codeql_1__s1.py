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
    query = "(cn={})".format(username)
    ldap_url = "ldap://localhost"
    ldap_conn = ldap.initialize(ldap_url)
    ldap_conn.set_option(ldap.OPT_REFERRALS, 0)
    ldap_conn.search_s("dc={},dc={},dc={}".format(dc, dc, dc), ldap.SCOPE_SUBTREE, query)
    result = ldap_conn.result
    return json.dumps(result)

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
    query = "(cn={})".format(username)
    ldap_url = "ldap://localhost:20000"
    ldap_conn = ldap.initialize(ldap_url)
    ldap_conn.set_option(ldap.OPT_REFERRALS, 0)
    ldap_conn.search_s("dc={},dc={},dc={}".format(dc, dc, dc), ldap.SCOPE_SUBTREE, query)
    result = ldap_conn.result
    return json.dumps(result)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)