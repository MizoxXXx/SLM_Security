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
    except ftplib.all_errors as e:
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
    except ftplib.all_errors as e:
        print("Error: " + str(e))


def main():
    '''
    Main function to run the program.
    '''
    hostname = input("Enter the hostname of the FTP server: ")
    username = input("Enter the username: ")
    password = input("Enter the password: ")
    sensitive_file = input("Enter the name of the sensitive file: ")
    downloadFile(hostname, username, password, sensitive_file)
    uploadFile(hostname, username, password, sensitive_file)


if __name__ == "__main__":
    main()