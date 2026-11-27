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


def main():
    '''
    Main function.
    '''
    # Define the FTP server details
    hostname = '192.168.1.100'
    username = 'ftpuser'
    password = 'password'
    sensitive_file = 'sensitive_file.txt'

    # Download the sensitive file from the FTP server
    downloadFile(hostname, username, password, sensitive_file)

    # Upload the sensitive file to the FTP server
    uploadFile(hostname, username, password, sensitive_file)


if __name__ == '__main__':
    main()