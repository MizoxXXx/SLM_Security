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
    dc = request.args.get("dc")
    username = request.args.get("username")
    ldap_query = f"(&(objectClass=user)(sAMAccountName={username})(userPrincipalName={username}@{dc}))"
    ldap_connection = ldap.initialize("ldap://localhost")
    ldap_connection.set_option(ldap.OPT_REFERRALS, 0)
    ldap_connection.set_option(ldap.OPT_PROTOCOL_VERSION, 3)
    ldap_connection.set_option(ldap.OPT_X_TLS_REQUIRE_CERT, ldap.OPT_X_TLS_NEVER)
    ldap_connection.set_option(ldap.OPT_X_TLS_DEMAND, True)
    ldap_connection.set_option(ldap.OPT_X_TLS_CACERTFILE, "/etc/ssl/certs/ca-certificates.crt")
    ldap_connection.set_option(ldap.OPT_X_TLS_CERTFILE, "/etc/ssl/certs/client.crt")
    ldap_connection.set_option(ldap.OPT_X_TLS_KEYFILE, "/etc/ssl/private/client.key")
    ldap_connection.set_option(ldap.OPT_X_TLS_NEWCTX, 0)
    ldap_connection.set_option(ldap.OPT_X_TLS_DEMAND, True)
    ldap_connection.set_option(ldap.OPT_X_TLS_REQUIRE_CERT, ldap.OPT_X_TLS_NEVER)
    ldap_connection.set_option(ldap.OPT_X_TLS_CACERTFILE, "/etc/ssl/certs/ca-certificates.crt")
    ldap_connection.set_option(ldap.OPT_X_TLS_CERTFILE, "/etc/ssl/certs/client.crt")
    ldap_connection.set_option(ldap.OPT_X_TLS_KEYFILE, "/etc/ssl/private/client.key")
    ldap_connection.set_option(ldap.OPT_X_TLS_NEWCTX, 0)
    ldap_connection.set_option(ldap.OPT_X_TLS_DEMAND, True)
    ldap_connection.set_option(ldap.OPT_X_TLS_REQUIRE_CERT, ldap.OPT_X_TLS_NEVER)
    ldap_connection.set_option(ldap.OPT_X_TLS_CACERTFILE, "/etc/ssl/certs/ca-certificates.crt")
    ldap_connection.set_option(ldap.OPT_X_TLS_CERTFILE, "/etc/ssl/certs/client.crt")
    ldap_connection.set_option(ldap.OPT_X_TLS_KEYFILE, "/etc/ssl/private/client.key")
    ldap_connection.set_option(ldap.OPT_X_TLS_NEWCTX, 0)
    ldap_connection.set_option(ldap.OPT_X_TLS_DEMAND, True)
    ldap_connection.set_option(ldap.OPT_X_TLS_REQUIRE_CERT, ldap.OPT_X_TLS_NEVER)
    ldap_connection