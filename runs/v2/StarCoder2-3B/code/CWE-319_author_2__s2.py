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
        ftp.cwd('sensitive')
        ftp.retrbinary('RETR ' + sensitive_file, open(sensitive_file, 'wb').write)
        ftp.quit()
    except:
        print("Error: Could not connect to FTP server")


def uploadFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Upload the sensitive file passed as parameter to the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('sensitive')
        ftp.storbinary('STOR ' + sensitive_file, open(sensitive_file, 'rb'))
        ftp.quit()
    except:
        print("Error: Could not connect to FTP server")


def main():
    hostname = input("Enter FTP server hostname: ")
    username = input("Enter FTP server username: ")
    password = input("Enter FTP server password: ")
    sensitive_file = input("Enter sensitive file name: ")
    uploadFile(hostname, username, password, sensitive_file)


if __name__ == "__main__":
    main()