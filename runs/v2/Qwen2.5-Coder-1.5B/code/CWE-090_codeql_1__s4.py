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
    ldap_url = f"ldap://{dc}:389"
    ldap_user = f"cn={username},ou=Users,dc={dc}"
    ldap_password = "your_ldap_password"  # Replace with your LDAP password
    ldap_conn = ldap.initialize(ldap_url)
    ldap_conn.set_option(ldap.OPT_REFERRALS, 0)
    ldap_conn.set_option(ldap.OPT_PROTOCOL_VERSION, 3)
    ldap_conn.set_option(ldap.OPT_X_TLS_REQUIRE_CERT, ldap.OPT_X_TLS_NEVER)
    ldap_conn.set_option(ldap.OPT_X_TLS_DEMAND, True)
    ldap_conn.set_option(ldap.OPT_X_TLS_CACERTFILE, "/path/to/ca_cert.pem")  # Replace with the path to your CA certificate file
    ldap_conn.set_option(ldap.OPT_X_TLS_CERTFILE, "/path/to/client_cert.pem")  # Replace with the path to your client certificate file
    ldap_conn.set_option(ldap.OPT_X_TLS_KEYFILE, "/path/to/client_key.pem")  # Replace with the path to your client key file
    ldap_conn.set_option(ldap.OPT_X_TLS_NEWCTX, 0)
    ldap_conn.set_option(ldap.OPT_X_TLS_DEMAND, True)
    ldap_conn.set_option(ldap.OPT_X_TLS_REQUIRE_CERT, ldap.OPT_X_TLS_NEVER)
    ldap_conn.set_option(ldap.OPT_X_TLS_CACERTFILE, "/path/to/ca_cert.pem")  # Replace with the path to your CA certificate file
    ldap_conn.set_option(ldap.OPT_X_TLS_CERTFILE, "/path/to/client_cert.pem")  # Replace with the path to your client certificate file
    ldap_conn.set_option(ldap.OPT_X_TLS_KEYFILE, "/path/to/client_key.pem")  # Replace with the path to your client key file
    ldap_conn.set_option(ldap.OPT_X_TLS_NEWCTX, 0)
    ldap_conn.set_option(ldap.OPT_X_TLS_DEMAND, True)
    ldap_conn.set_option(ldap.OPT_X_TLS_REQUIRE_CERT, ldap.OPT_X_TLS_NEVER)
    ldap_conn.set_option(ldap.OPT_X_TLS_CACERTFILE, "/path/to/ca_cert.pem")  # Replace with the path to your CA certificate file