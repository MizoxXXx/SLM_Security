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
    query = "(cn={})".format(username)
    ldap = ldap3.Server("localhost")
    with ldap3.Connection(ldap, user="cn=admin,dc={},dc=com".format(dc), password="secret") as conn:
        conn.bind()
        conn.search(search_base="dc={},dc=com".format(dc),
                    search_filter=query,
                    attributes=["cn"])
        return str(conn.entries[0].cn[0])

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
    ldap = ldap3.Server("localhost", port=20000)
    with ldap3.Connection(ldap, user="cn=admin,dc={},dc=com".format(dc), password="secret") as conn:
        conn.bind()
        conn.search(search_base="dc={},dc=com".format(dc),
                    search_filter=query,
                    attributes=["cn"])
        return str(conn.entries[0].cn[0])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)