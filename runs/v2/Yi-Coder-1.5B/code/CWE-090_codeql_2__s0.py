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
    query = "(&(objectClass=user)(cn={})(mail={}))".format(username, username)
    with ldap3.Connection(ldap3.Server("localhost"),
                          client_strategy=ldap3.AllOrNothingStrategy(),
                          auto_bind=True) as conn:
        conn.search(search_base="dc={}".format(dc),
                    search_filter=query,
                    attributes=["cn", "mail"])
        if conn.result_count == 1:
            return "{} <{}>".format(conn.entries[0]["cn"][0], conn.entries[0]["mail"][0])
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
    query = "(&(objectClass=user)(cn={})(mail={}))".format(username, username)
    with ldap3.Connection(ldap3.Server("localhost", 20000),
                          client_strategy=ldap3.AllOrNothingStrategy(),
                          auto_bind=True) as conn:
        conn.search(search_base="dc={}".format(dc),
                    search_filter=query,
                    attributes=["cn", "mail"])
        if conn.result_count == 1:
            return "{} <{}>".format(conn.entries[0]["cn"][0], conn.entries[0]["mail"][0])
        else:
            return "User not found"

if __name__ == '__main__':
    app.run