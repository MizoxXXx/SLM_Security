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
        print("Downloaded file: " + sensitive_file)
    except Exception as e:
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
        print("Uploaded file: " + sensitive_file)
    except Exception as e:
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
        print("Deleted file: " + sensitive_file)
    except Exception as e:
        print("Error: " + str(e))


def listFiles(hostname, username, password):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    List all files in the current directory of the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('/home/ftpuser')
        files = ftp.nlst()
        ftp.quit()
        print("Files in the current directory: " + str(files))
    except Exception as e:
        print("Error: " + str(e))


def main():
    '''
    Main function to test the FTP functions.
    '''
    hostname = 'ftp.example.com'
    username = 'ftpuser'
    password = 'password'
    sensitive_file = 'sensitive_file.txt'

    # Download the sensitive file from the FTP