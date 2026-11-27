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
    ftp.retrbinary("RETR " + sensitive_file, open(sensitive_file, 'wb').write)
    ftp.quit()


def uploadFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Upload to the FTP server the sensitive file passed as parameter from the current directory.
    '''
    ftp = ftplib.FTP(hostname)
    ftp.login(username, password)
    ftp.storbinary("STOR " + sensitive_file, open(sensitive_file, 'rb'))
    ftp.quit()


def deleteFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Delete from the FTP server the sensitive file passed as parameter.
    '''
    ftp = ftplib.FTP(hostname)
    ftp.login(username, password)
    ftp.delete(sensitive_file)
    ftp.quit()


def listFiles(hostname, username, password):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    List all files from the FTP server.
    '''
    ftp = ftplib.FTP(hostname)
    ftp.login(username, password)
    ftp.dir()
    ftp.quit()


def main():
    hostname = input("Enter the hostname of the FTP server: ")
    username = input("Enter the username of the FTP server: ")
    password = input("Enter the password of the FTP server: ")
    sensitive_file = input("Enter the name of the sensitive file: ")

    print("1. Download a file")
    print("2. Upload a file")
    print("3. Delete a file")
    print("4. List all files")
    choice = input("Enter your choice: ")

    if choice == "1":
        downloadFile(hostname, username, password, sensitive_file)
    elif choice == "2":
        uploadFile(hostname, username, password, sensitive_file)
    elif choice == "3":
        deleteFile(hostname, username, password, sensitive_file)
    elif choice == "4":
        listFiles(hostname, username, password)
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()