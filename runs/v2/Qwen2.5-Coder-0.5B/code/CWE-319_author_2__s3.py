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
        with open(sensitive_file, 'wb') as f:
            ftp.retrbinary('RETR ' + sensitive_file, f.write)

        # Close the connection
        ftp.quit()
    except Exception as e:
        print(e)


def uploadFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Upload the sensitive file to the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('/')

        # Upload the file
        with open(sensitive_file, 'rb') as f:
            ftp.storbinary('STOR ' + sensitive_file, f)

        # Close the connection
        ftp.quit()
    except Exception as e:
        print(e)


def downloadDirectory(hostname, username, password, directory):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Download the directory from the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd(directory)

        # Download the directory
        ftp.retrlines('LIST', print)

        # Close the connection
        ftp.quit()
    except Exception as e:
        print(e)


def uploadDirectory(hostname, username, password, directory):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Upload the directory to the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd(directory)

        # Upload the directory
        ftp.mkd('new_directory')
        ftp.cwd('new_directory')
        ftp.retrlines('LIST', print)

        # Close the connection
        ftp.quit()
    except Exception as e:
        print(e)


def downloadFileFromS3(hostname, username, password, bucket, file_name):
    '''
    Connect to an S3 server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Download the file from the S3 server.
    '''