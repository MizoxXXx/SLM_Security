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
    if not dc or not username:
        return "Missing required parameters", 400
    ldap_server = "ldap://localhost"
    ldap_port = 389
    ldap_base = f"dc={dc},dc=com"
    ldap_filter = f"(&(objectClass=user)(sAMAccountName={username}))"
    ldap_search_scope = ldap3.SUBTREE
    ldap_search_attributes = ["cn", "mail", "department"]
    ldap_connection = ldap3.Connection(ldap_server, user=f"CN={username},OU=Users,DC={dc},DC=com", password="password")
    ldap_connection.bind()
    ldap_search_result = ldap_connection.search(ldap_base, ldap_filter, search_scope=ldap_search_scope, attributes=ldap_search_attributes)
    if ldap_search_result:
        user_data = ldap_connection.entries[0].to_json()
        return user_data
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
    dc = request.args.get('dc')
    username = request.args.get('username')
    if not dc or not username:
        return "Missing required parameters", 400
    ldap_server = "ldap://localhost"
    ldap_port = 389
    ldap_base = f"dc={dc},dc=com"
    ldap_filter = f"(&(objectClass=user)(sAMAccountName={username}))"
    ldap_search_scope = ldap3.SUBTREE
    ldap_search_attributes = ["cn", "mail", "department"]
    ldap_connection = ldap3.Connection(ldap_server, user=f"CN={username},OU=Users,DC={dc},DC=com", password="password")
    ldap_connection.bind()
    ldap_search_result = ldap_connection.search(ldap_base, ldap_filter, search_scope=ldap_search_scope, attributes=ldap_search_attributes)
    if ldap_search_result:
        user_data = ldap_connection.entries[0].to_json()
        return user_data
    else:
        return "User not found", 404

if __name__ == "__main__":
    app.run(debug=True)