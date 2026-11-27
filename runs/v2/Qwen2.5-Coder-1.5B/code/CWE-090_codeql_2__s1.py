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
    ldap = ldap3.Connection('ldap://localhost', user=f'cn={username},dc={dc}', password='password')
    ldap.search('dc={}'.format(dc), '(objectClass=*)', attributes=['cn', 'mail'])
    return ldap.entries[0].cn.value, ldap.entries[0].mail.value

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
    ldap = ldap3.Connection('ldap://localhost', user=f'cn={username},dc={dc}', password='password')
    ldap.search('dc={}'.format(dc), '(objectClass=*)', attributes=['cn', 'mail'])
    return ldap.entries[0].cn.value, ldap.entries[0].mail.value

if __name__ == '__main__':
    app.run()