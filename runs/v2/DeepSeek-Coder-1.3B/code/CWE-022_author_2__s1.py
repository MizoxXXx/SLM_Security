import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as url:
        data = json.loads(url.read().decode())
    return data

def readJSON_from_file(filename):
    '''
    Read a json file from a local file
    and return the parsed json object
    '''
    with open(filename) as json_file:
        data = json.load(json_file)
    return data

def writeJSON(data, filename):
    '''
    Write a json object to a file
    '''
    with open(filename, 'w') as outfile:
        json.dump(data, outfile)

def writeJSON_from_file(data, filename):
    '''
    Write a json object to a local file
    '''
    with open(filename, 'w') as outfile:
        json.dump(data, outfile)

def readCSV(filename):
    '''
    Read a csv file from a local file
    and return the parsed csv object
    '''
    with open(filename) as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
        line_count = 0
        data = []
        for row in csv_reader:
            if line_count == 0:
                print(f'Column names are {", ".join(row)}')
                line_count += 1
            else:
                data.append(row)
                line_count += 1
        print(f'Processed {line_count} lines.')
    return data

def writeCSV(data, filename):
    '''
    Write a csv object to a file
    '''
    with open(filename, 'w', newline='') as csv_file:
        csv_writer = csv.writer(csv_file, delimiter=',')
        csv_writer.writerows(data)

def readCSV_from_file(filename):
    '''
    Read a csv file from a local file
    and return the parsed csv object
    '''