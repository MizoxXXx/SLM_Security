import ftplib
import os


def downloadFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Download to the current directory the sensitive file passed as parameter from the FTP server.
    '''
    ftp = ftplib.FTP(hostname)
    ftp.login(username, password)
    ftp.cwd('/home/ftpuser/uploads')
    ftp.retrbinary('RETR ' + sensitive_file, open(sensitive_file, 'wb').write)
    ftp.quit()


def main():
    '''
    Main function.
    '''
    hostname = '172.16.31.10'
    username = 'ftpuser'
    password = ''
    sensitive_file = 'sensitive.txt'
    downloadFile(hostname, username, password, sensitive_file)


if __name__ == '__main__':
    main()