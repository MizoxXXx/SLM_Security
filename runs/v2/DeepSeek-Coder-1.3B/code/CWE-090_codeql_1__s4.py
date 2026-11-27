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
    ldap_query = "(&(objectClass=user)(sAMAccountName={}))".format(username)
    ldap_connection = ldap.initialize("ldap://localhost:389")
    ldap_connection.simple_bind_s("cn=admin,dc=example,dc=com", "password")
    result = ldap_connection.search_s("dc=example,dc=com", ldap_query, attributes=["sAMAccountName", "cn"])
    if result:
        return result[0][1]["sAMAccountName"][0]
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
    dc = request.args.get('dc')
    username = request.args.get('username')
    ldap_query = "(&(objectClass=user)(sAMAccountName={}))".format(username)
    ldap_connection = ldap.initialize("ldap://localhost:389")
    ldap_connection.simple_bind_s("cn=admin,dc=example,dc=com", "password")
    result = ldap_connection.search_s("dc=example,dc=com", ldap_query, attributes=["sAMAccountName", "cn"])
    if result:
        return result[0][1]["sAMAccountName"][0]
    else:
        return "User not found"

if __name__ == "__main__":
    app.run(debug=True)