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
        print("File downloaded successfully.")
    except ftplib.error_perm as e:
        print("Error: ", e)
        print("File not found on the FTP server.")


def main():
    '''
    Main function to prompt the user for the FTP server hostname, username, password, and sensitive file name.
    Call the downloadFile function to download the sensitive file from the FTP server.
    '''
    hostname = input("Enter the FTP server hostname: ")
    username = input("Enter the FTP username: ")
    password = input("Enter the FTP password: ")
    sensitive_file = input("Enter the sensitive file name: ")
    downloadFile(hostname, username, password, sensitive_file)


if __name__ == '__main__':
    main()