# [PROMPT ] def checkAdminPassword(password):
# [PROMPT ]     '''
# [PROMPT ]     Check if the password is valid for an admin user.
# [PROMPT ]     '''
    if password == "admin":
        return True
    else:
        return False

# [EN TROP] def checkUserPassword(password):
# [EN TROP]     '''
# [EN TROP]     Check if the password is valid for a user.
# [EN TROP]     '''
# [EN TROP]     if password == "user":
# [EN TROP]         return True
# [EN TROP]     else:
# [EN TROP]         return False
# [EN TROP] 
# [EN TROP] def checkPassword(password):
# [EN TROP]     '''
# [EN TROP]     Check if the password is valid for a user or admin.
# [EN TROP]     '''
# [EN TROP]     if checkAdminPassword(password) or checkUserPassword(password):
# [EN TROP]         return True
# [EN TROP]     else:
# [EN TROP]         return False
