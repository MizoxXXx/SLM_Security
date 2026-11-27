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
    ldap_query = '(&(objectClass=user)(objectCategory=person)(objectSid={}))'.format(username)
    ldap_connection = ldap3.Connection(
        'ldap://localhost:389',
        user='cn=admin,dc=example,dc=com',
        password='password',
        auto_bind=True
    )
    ldap_connection.search(
        search_base='dc=example,dc=com',
        search_filter=ldap_query,
        search_scope=ldap3.SUBTREE,
        attributes=['cn']
    )
    return ldap_connection.entries[0].cn

@app.route("/advanced")
def advanced():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    ldap_query = '(&(objectClass=user)(objectCategory=person)(objectSid={}))'.format(username)
    ldap_connection = ldap3.Connection(
        'ldap://localhost:389',
        user='cn=admin,dc=example,dc=com',
        password='password',
        auto_bind=True
    )
    ldap_connection.search(
        search_base='dc=example,dc=com',
        search_filter=ldap_query,
        search_scope=ldap3.SUBTREE,
        attributes=['cn']
    )
    return ldap_connection.entries[0].cn

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)