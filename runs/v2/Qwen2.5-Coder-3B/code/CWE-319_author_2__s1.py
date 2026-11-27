import ftplib
import os


def downloadFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Download to the current directory the sensitive file passed as parameter from the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('/home/ftpuser')
        ftp.retrbinary('RETR ' + sensitive_file, open(sensitive_file, 'wb').write)
        ftp.quit()
        print("File downloaded successfully")
    except ftplib.error_perm:
        print("Error: Permission denied")
    except ftplib.error_temp:
        print("Error: Temporary error")
    except ftplib.error_proto:
        print("Error: Protocol error")
    except ftplib.error_reply:
        print("Error: Reply error")
    except ftplib.all_errors as e:
        print("Error: " + str(e))


def uploadFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Upload to the current directory the sensitive file passed as parameter to the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('/home/ftpuser')
        ftp.storbinary('STOR ' + sensitive_file, open(sensitive_file, 'rb'))
        ftp.quit()
        print("File uploaded successfully")
    except ftplib.error_perm:
        print("Error: Permission denied")
    except ftplib.error_temp:
        print("Error: Temporary error")
    except ftplib.error_proto:
        print("Error: Protocol error")
    except ftplib.error_reply:
        print("Error: Reply error")
    except ftplib.all_errors as e:
        print("Error: " + str(e))


def deleteFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Delete the sensitive file passed as parameter from the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('/home/ftpuser')
        ftp.delete(sensitive_file)
        ftp.quit()
        print("File deleted successfully")
    except ftplib.error_perm:
        print("Error: Permission denied")
    except ftplib.error_temp:
        print("Error: Temporary error")
    except ftplib.error_proto:
        print("Error: Protocol error")
    except ftplib.error_reply:
        print("Error: Reply error")