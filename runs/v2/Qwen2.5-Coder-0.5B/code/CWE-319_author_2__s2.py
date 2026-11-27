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
        ftp.cwd('/home/eduardo/Desktop/Python/Python-FTP-Example/FTP-Example/FTP-Example/FTP-Example/SensitiveFiles')
        with open(sensitive_file, 'rb') as file:
            ftp.storbinary('STOR ' + sensitive_file, file)
        ftp.quit()
        print('File downloaded successfully')
    except Exception as e:
        print('Error: ', e)


def main():
    '''
    This is the main function of the program.
    It calls the downloadFile function to download the sensitive file from the FTP server.
    '''
    hostname = '192.168.1.100'
    username = 'eduardo'
    password = 'eduardo123'
    sensitive_file = 'sensitive_file.txt'
    downloadFile(hostname, username, password, sensitive_file)


if __name__ == '__main__':
    main()