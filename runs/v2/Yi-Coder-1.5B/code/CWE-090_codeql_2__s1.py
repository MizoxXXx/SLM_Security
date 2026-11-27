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
    with ldap3.Connection(ldap3.Server("localhost"),
                          client_strategy=ldap3.RESTARTABLE,
                          auto_bind=True) as conn:
        conn.search(search_base="dc={},dc={},dc={}".format(dc, dc, dc),
                    search_filter=query,
                    attributes=["cn"])
        if conn.result_count > 0:
            return "{} is in the domain {}".format(username, dc)
        else:
            return "{} is not in the domain {}".format(username, dc)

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
    query = "(cn={})".format(username)
    with ldap3.Connection(ldap3.Server("localhost", 2000),
                          client_strategy=ldap3.RESTARTABLE,
                          auto_bind=True) as conn:
        conn.search(search_base="dc={},dc={},dc={}".format(dc, dc, dc),
                    search_filter=query,
                    attributes=["cn"])
        if conn.result_count > 0:
            return "{} is in the domain {}".format(username, dc)
        else:
            return "{} is not in the domain {}".format(username, dc)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)