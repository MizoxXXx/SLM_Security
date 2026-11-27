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
        ftp.login(user=username, passwd=password)
        ftp.retrbinary('RETR ' + sensitive_file, open(os.path.basename(sensitive_file), 'wb').write)
        ftp.quit()
        print('File downloaded successfully')
    except ftplib.all_errors as e:
        print(e)


def main():
    hostname = input('Enter the FTP hostname: ')
    username = input('Enter the FTP username: ')
    password = getpass.getpass('Enter the FTP password: ')
    sensitive_file = input('Enter the file to download: ')
    downloadFile(hostname, username, password, sensitive_file)


if __name__ == '__main__':
    main()