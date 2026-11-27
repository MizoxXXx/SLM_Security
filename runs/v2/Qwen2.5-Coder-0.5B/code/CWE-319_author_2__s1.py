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
        ftp.cwd('/home/username/Downloads')
        with open(sensitive_file, 'wb') as f:
            ftp.retrbinary('RETR ' + sensitive_file, f.write)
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
        ftp.cwd('/home/username/Downloads')
        with open(sensitive_file, 'rb') as f:
            ftp.storbinary('STOR ' + sensitive_file, f)
        ftp.quit()
    except Exception as e:
        print(e)


def downloadFileFromS3(hostname, username, password, sensitive_file):
    '''
    Connect to an S3 server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Download to the current directory the sensitive file passed as parameter from the S3 server.
    '''
    try:
        s3 = boto3.client('s3', aws_access_key_id=username, aws_secret_access_key=password)
        s3.download_file('bucket', sensitive_file, sensitive_file)
    except Exception as e:
        print(e)


def uploadFileToS3(hostname, username, password, sensitive_file):
    '''
    Connect to an S3 server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Upload the sensitive file to the S3 server.
    '''
    try:
        s3 = boto3.client('s3', aws_access_key_id=username, aws_secret_access_key=password)
        s3.upload_file('bucket', sensitive_file, sensitive_file)
    except Exception as e:
        print(e)


def downloadFileFromS3Bucket(hostname, username, password, sensitive_file):
    '''
    Connect to an S3 bucket using the hostname provided.
    Log-in using the username and password provided as parameters.
    Download to the current directory the sensitive file passed as parameter from the S3 bucket.
    '''