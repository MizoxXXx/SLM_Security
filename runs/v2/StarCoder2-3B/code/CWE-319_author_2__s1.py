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
        ftp.cwd('sensitive_files')
        ftp.retrbinary('RETR ' + sensitive_file, open(sensitive_file, 'wb').write)
        ftp.quit()
    except:
        print('Error: Could not download file from FTP server')


def main():
    '''
    Main function.
    '''
    hostname = 'ftp.example.com'
    username = 'anonymous'
    password = ''
    sensitive_file = 'sensitive_file.txt'
    downloadFile(hostname, username, password, sensitive_file)


if __name__ == '__main__':
    main()