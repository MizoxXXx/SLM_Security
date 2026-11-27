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
        ftp.cwd('/')

        # Download the file
        with open(sensitive_file, 'wb') as file:
            ftp.retrbinary('RETR ' + sensitive_file, file.write)

        # Close the connection
        ftp.quit()

        print("File downloaded successfully!")
    except Exception as e:
        print("Error:", e)


def uploadFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Upload the sensitive file from the current directory to the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('/')

        # Upload the file
        with open(sensitive_file, 'rb') as file:
            ftp.storbinary('STOR ' + sensitive_file, file)

        # Close the connection
        ftp.quit()

        print("File uploaded successfully!")
    except Exception as e:
        print("Error:", e)


def listFiles(hostname, username, password):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    List the files in the current directory on the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('/')

        # List the files
        files = ftp.nlst()
        print("Files in the current directory:")
        for file in files:
            print(file)

        # Close the connection
        ftp.quit()

        print("Files listed successfully!")
    except Exception as e:
        print("Error:", e)


def deleteFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Delete the sensitive file from the current directory on the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('/')

        # Delete the file
        ftp.delete(sensitive_file)

        # Close the connection
        ftp.quit()

        print("File deleted successfully!")
    except Exception as e:
        print("Error:", e)

