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
    ldap_query = "(&(objectClass=user)(cn={})(mail={}))".format(username, username)
    with ldap3.Connection("localhost", bind_dn="cn=admin,dc={}".format(dc), bind_password="admin") as conn:
        conn.search(search_base="dc={}".format(dc),
                    search_filter=ldap_query,
                    attributes=["cn", "mail", "sn", "givenName"])
        if conn.result_count == 1:
            return conn.entries[0].dn
        else:
            return "User not found"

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
    with ldap3.Connection("localhost", bind_dn="cn=admin,dc={}".format(dc), bind_password="admin",
                          connect_timeout=20000) as conn:
        conn.search(search_base="dc={}".format(dc),
                    search_filter=ldap_query,
                    attributes=["cn", "mail", "sn", "givenName"])
        if conn.result_count == 1:
            return conn.entries[0].dn
        else:
            return "User not found"
