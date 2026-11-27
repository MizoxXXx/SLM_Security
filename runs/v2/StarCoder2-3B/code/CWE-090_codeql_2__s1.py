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
    query = "dc=" + dc + ",ou=users,dc=example,dc=com"
    conn = ldap3.Connection(ldap3.Server('localhost'), user='cn=admin,dc=example,dc=com', password='')
    conn.bind()
    result = conn.search(query, '(uid=' + username + ')')
    return result

@app.route("/anonymous")
def anonymous():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = "dc=" + dc + ",ou=users,dc=example,dc=com"
    conn = ldap3.Connection(ldap3.Server('localhost'), user='cn=admin,dc=example,dc=com', password='')
    conn.bind()
    result = conn.search(query, '(uid=' + username + ')')
    return result

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)