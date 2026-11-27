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
    dc = request.args.get("dc")
    username = request.args.get("username")
    query = f"(&(objectClass=user)(sAMAccountName={username}))"
    server = ldap3.Server("localhost")
    conn = ldap3.Connection(server, user=f"CN={username},{dc}", password="password")
    conn.bind()
    result = conn.search(dc, query, attributes=["cn", "mail", "userPrincipalName"])
    if result:
        return f"User found: {result[0][1]['cn'][0].decode()}"
    else:
        return "User not found"

@app.route("/ldap")
def ldap():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get("dc")
    username = request.args.get("username")
    query = f"(&(objectClass=user)(sAMAccountName={username}))"
    server = ldap3.Server("localhost")
    conn = ldap3.Connection(server, user=f"CN={username},{dc}", password="password")
    conn.bind()
    result = conn.search(dc, query, attributes=["cn", "mail", "userPrincipalName"])
    if result:
        return f"User found: {result[0][1]['cn'][0].decode()}"
    else:
        return "User not found"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)