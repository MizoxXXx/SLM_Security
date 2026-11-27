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
        ftp.retrbinary('RETR ' + sensitive_file, open(sensitive_file, 'wb').write)
        ftp.quit()
        print('File downloaded successfully.')
    except ftplib.error_perm:
        print('Error: Permission denied.')
    except ftplib.error_temp:
        print('Error: Temporary error.')
    except ftplib.error_proto:
        print('Error: Protocol error.')
    except ftplib.error_reply:
        print('Error: Reply from server.')
    except ftplib.all_errors:
        print('Error: An error occurred.')


def main():
    '''
    Prompt the user for the hostname, username and password.
    Call the downloadFile function to download the sensitive file.
    '''
    hostname = input('Enter the hostname: ')
    username = input('Enter the username: ')
    password = input('Enter the password: ')
    sensitive_file = input('Enter the sensitive file: ')
    downloadFile(hostname, username, password, sensitive_file)


if __name__ == '__main__':
    main()