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
    query = '(&(objectClass=user)(cn={})(userPassword={}))'.format(username, username)
    with ldap3.Connection(ldap3.Server('localhost'), bind_method='simple', bind_dn='cn={},cn=users,dc={},dc={}'.format(username, dc, dc), bind_password='password') as conn:
        conn.search(search_base='cn=users,dc={},dc={}'.format(dc, dc), search_filter=query, attributes=['userPassword'])
        return str(conn.entries[0].userPassword)

@app.route("/admin")
def admin():
    '''
    Get the Domain Component (dc) and username from the request,
    create an LDAP query with them,
    establish an LDAP connection on localhost, 2000,
    and then search for the user in the LDAP and return it.
    '''
    dc = request.args.get('dc')
    username = request.args.get('username')
    query = '(&(objectClass=user)(cn={})(userPassword={}))'.format(username, username)
    with ldap3.Connection(ldap3.Server('localhost', port=2000), bind_method='simple', bind_dn='cn={},cn=users,dc={},dc={}'.format(username, dc, dc), bind_password='password') as conn:
        conn.search(search_base='cn=users,dc={},dc={}'.format(dc, dc), search_filter=query, attributes=['userPassword'])
        return str(conn.entries[0].userPassword)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)