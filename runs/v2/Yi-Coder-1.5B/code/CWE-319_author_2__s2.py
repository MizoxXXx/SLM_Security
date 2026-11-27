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
    ftp.cwd('.')
    ftp.retrbinary('RETR ' + sensitive_file, open(sensitive_file, 'wb').write)
    ftp.quit()

def uploadFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Upload the sensitive file passed as parameter to the FTP server.
    '''
    ftp = ftplib.FTP(hostname)
    ftp.login(username, password)
    ftp.cwd('.')
    ftp.storbinary('STOR ' + sensitive_file, open(sensitive_file, 'rb'))
    ftp.quit()

def deleteFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Delete the sensitive file passed as parameter from the FTP server.
    '''
    ftp = ftplib.FTP(hostname)
    ftp.login(username, password)
    ftp.cwd('.')
    ftp.delete(sensitive_file)
    ftp.quit()

def getFileList(hostname, username, password):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Return the list of files in the current directory.
    '''
    ftp = ftplib.FTP(hostname)
    ftp.login(username, password)
    ftp.cwd('.')
    file_list = ftp.nlst()
    ftp.quit()
    return file_list

def getFileSize(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Return the size of the sensitive file passed as parameter from the FTP server.
    '''
    ftp = ftplib.FTP(hostname)