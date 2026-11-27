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
    ldap_query = '(&(objectClass=user)(sAMAccountName={}))'.format(username)
    ldap_connection = ldap.initialize('ldap://localhost:389')
    ldap_connection.simple_bind_s('cn=admin,dc=example,dc=com', 'password')
    ldap_result = ldap_connection.search_s('dc=example,dc=com', ldap_query, attributes=['cn'])
    return ldap_result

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
    ldap_query = '(&(objectClass=user)(sAMAccountName={}))'.format(username)
    ldap_connection = ldap.initialize('ldap://localhost:389')
    ldap_connection.simple_bind_s('cn=admin,dc=example,dc=com', 'password')
    ldap_result = ldap_connection.search_s('dc=example,dc=com', ldap_query, attributes=['cn'])
    return ldap_result

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)