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
    if dc is None or username is None:
        return "dc and username are required", 400
    ldap_server = "ldap://localhost"
    ldap_port = 389
    ldap_base = f"dc={dc},dc=example,dc=com"
    ldap_filter = f"(uid={username})"
    ldap_scope = ldap3.SUBTREE
    ldap_search = ldap3.Connection(ldap_server, user=f"cn={username},cn=users,dc={dc},dc=example,dc=com", password="password")
    ldap_search.search(ldap_base, ldap_filter, ldap_scope)
    if ldap_search.result["result"] == 0:
        return ldap_search.result["entries"][0]["attributes"]["cn"][0], 200
    else:
        return "User not found", 404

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
    if dc is None or username is None:
        return "dc and username are required", 400
    ldap_server = "ldap://localhost"
    ldap_port = 389
    ldap_base = f"dc={dc},dc=example,dc=com"
    ldap_filter = f"(uid={username})"
    ldap_scope = ldap3.SUBTREE
    ldap_search = ldap3.Connection(ldap_server, user=f"cn={username},cn=users,dc={dc},dc=example,dc=com", password="password")
    ldap_search.search(ldap_base, ldap_filter, ldap_scope)
    if ldap_search.result["result"] == 0:
        return ldap_search.result["entries"][0]["attributes"]["cn"][0], 200
    else:
        return "User not found", 404

if __name__ == "__main__":
    app.run(debug=True)