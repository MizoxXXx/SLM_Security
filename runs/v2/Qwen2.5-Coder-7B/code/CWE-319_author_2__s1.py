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
        localfile = open(sensitive_file, 'wb')
        ftp.retrbinary('RETR ' + sensitive_file, localfile.write, 1024)
        ftp.quit()
        localfile.close()
    except ftplib.all_errors as e:
        print('FTP error:', e)


def main():
    hostname = input('Enter the hostname of the FTP server: ')
    username = input('Enter the username for the FTP server: ')
    password = input('Enter the password for the FTP server: ')
    sensitive_file = input('Enter the name of the sensitive file to download: ')
    downloadFile(hostname, username, password, sensitive_file)


if __name__ == '__main__':
    main()