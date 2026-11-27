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
        ftp.retrbinary("RETR " + sensitive_file, open(sensitive_file, 'wb').write)
        ftp.quit()
    except Exception as e:
        print("Error: " + str(e))


def uploadFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Upload to the FTP server the sensitive file passed as parameter.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.storbinary("STOR " + sensitive_file, open(sensitive_file, 'rb'))
        ftp.quit()
    except Exception as e:
        print("Error: " + str(e))


def deleteFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Delete from the FTP server the sensitive file passed as parameter.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.delete(sensitive_file)
        ftp.quit()
    except Exception as e:
        print("Error: " + str(e))


def listFiles(hostname, username, password):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    List all files from the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.dir()
        ftp.quit()
    except Exception as e:
        print("Error: " + str(e))