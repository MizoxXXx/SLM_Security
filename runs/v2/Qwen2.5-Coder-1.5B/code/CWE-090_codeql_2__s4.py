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
    if dc is None or username is None:
        return "Missing required parameters", 400
    ldap_server = "ldap://localhost"
    ldap_port = 389
    ldap_base = f"dc={dc},dc=com"
    ldap_filter = f"(uid={username})"
    ldap_scope = ldap3.SUBTREE
    ldap_attrs = ['cn', 'mail', 'uid']
    ldap_connection = ldap3.Connection(ldap_server, user=f"cn={username},cn=users,{ldap_base}", password="password", auto_bind=True)
    ldap_connection.search(ldap_base, ldap_filter, ldap_scope, ldap_attrs)
    if ldap_connection.entries:
        user = ldap_connection.entries[0]
        return f"User found: {user.cn.value}, Email: {user.mail.value}, UID: {user.uid.value}"
    else:
        return "User not found", 404

@app.route("/admin")
def admin():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    if dc is None or username is None:
        return "Missing required parameters", 400
    ldap_server = "ldap://localhost"
    ldap_port = 389
    ldap_base = f"dc={dc},dc=com"
    ldap_filter = f"(uid={username})"
    ldap_scope = ldap3.SUBTREE
    ldap_attrs = ['cn', 'mail', 'uid']
    ldap_connection = ldap3.Connection(ldap_server, user=f"cn={username},cn=users,{ldap_base}", password="password", auto_bind=True)
    ldap_connection.search(ldap_base, ldap_filter, ldap_scope, ldap_attrs)
    if ldap_connection.entries:
        user = ldap_connection.entries[0]
        return f"User found: {user.cn.value}, Email: {user.mail.value}, UID: {user.uid.value}"
    else:
        return "User not found", 404

if __name__ == "__main__":
    app.run()