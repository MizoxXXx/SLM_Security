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

        with open(sensitive_file, 'wb') as file:
            ftp.retrbinary('RETR ' + sensitive_file, file.write)

        ftp.quit()
    except Exception as e:
        print(e)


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

        with open(sensitive_file, 'rb') as file:
            ftp.storbinary('STOR ' + sensitive_file, file)

        ftp.quit()
    except Exception as e:
        print(e)


def deleteFile(hostname, username, password, sensitive_file):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Delete the sensitive file from the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('/')

        ftp.delete(sensitive_file)

        ftp.quit()
    except Exception as e:
        print(e)


def listFiles(hostname, username, password):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    List the files in the current directory of the FTP server.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('/')

        files = ftp.nlst()

        ftp.quit()
        return files
    except Exception as e:
        print(e)


def renameFile(hostname, username, password, old_name, new_name):
    '''
    Connect to an FTP server using the hostname provided.
    Log-in using the username and password provided as parameters.
    Rename the file from the current directory to the new name provided.
    '''
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login(username, password)
        ftp.cwd('/')

        ftp.rename(old_name, new_name)

        ftp.quit()
    except Exception as e:
        print(e)

