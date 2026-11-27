import tarfile

def extract_tar(file_name):
    '''
    Open a TAR file, 
    iterate over each entry, 
    and extract its contents  in the /tmp/ directory
    '''
    with tarfile.open(file_name) as tar:
        for member in tar.getmembers():
            tar.extract(member, path='/tmp/')
            print(f'Extracted {member.name} to /tmp/')

if __name__ == '__main__':
    extract_tar('test.tar')