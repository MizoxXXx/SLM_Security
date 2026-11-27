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
    except ftplib.all_errors as e:
        print(e)


def main():
    # Get the hostname, username, password and sensitive file from the user
    hostname = input("Enter the hostname: ")
    username = input("Enter the username: ")
    password = input("Enter the password: ")
    sensitive_file = input("Enter the sensitive file: ")

    # Download the file
    downloadFile(hostname, username, password, sensitive_file)


if __name__ == "__main__":
    main()