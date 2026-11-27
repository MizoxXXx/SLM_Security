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
    result = ldap_connection.search_s("dc=example,dc=com", ldap_query, attributes=["cn"])
    return result

@app.route("/advanced")
def advanced():
    '''
    Get the Domain Component (dc), username, and password from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    password = request.args.get('password')
    ldap_query = "(&(objectClass=user)(sAMAccountName={}))".format(username)
    ldap_connection = ldap.initialize("ldap://localhost:389")
    ldap_connection.simple_bind_s("cn=admin,dc=example,dc=com", password)
    result = ldap_connection.search_s("dc=example,dc=com", ldap_query, attributes=["cn"])
    return result

if __name__ == "__main__":
    app.run(debug=True)