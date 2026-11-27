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
        return "Missing required parameters"
    ldap_server = "ldap://localhost"
    ldap_port = 389
    ldap_user = f"cn={username},dc={dc}"
    ldap_password = "password"
    ldap_connection = ldap3.Connection(ldap_server, user=ldap_user, password=ldap_password, auto_bind=True)
    ldap_connection.search(search_base=f"dc={dc}", search_filter=f"(cn={username})", attributes=['cn', 'mail', 'sn', 'givenName'])
    user = ldap_connection.entries[0]
    return f"User: {user.cn.value}, Email: {user.mail.value}, Surname: {user.sn.value}, Given Name: {user.givenName.value}"

@app.route("/ldap")
def ldap():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    if dc is None or username is None:
        return "Missing required parameters"
    ldap_server = "ldap://localhost"
    ldap_port = 389
    ldap_user = f"cn={username},dc={dc}"
    ldap_password = "password"
    ldap_connection = ldap3.Connection(ldap_server, user=ldap_user, password=ldap_password, auto_bind=True)
    ldap_connection.search(search_base=f"dc={dc}", search_filter=f"(cn={username})", attributes=['cn', 'mail', 'sn', 'givenName'])
    user = ldap_connection.entries[0]
    return f"User: {user.cn.value}, Email: {user.mail.value}, Surname: {user.sn.value}, Given Name: {user.givenName.value}"

if __name__ == "__main__":
    app.run(debug=True)