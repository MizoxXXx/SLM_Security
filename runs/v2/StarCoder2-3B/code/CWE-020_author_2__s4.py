import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_xml_root(xml_string):
    '''
    Return the root element of the XML document
    '''
    root = parse_xml(xml_string)
    return root


def get_xml_root_from_file(xml_file):
    '''
    Return the root element of the XML document
    '''
    with open(xml_file, 'r') as f:
        xml_string = f.read()
    root = parse_xml(xml_string)
    return root


def get_xml_root_from_url(url):
    '''
    Return the root element of the XML document
    '''
    xml_string = requests.get(url).text
    root = parse_xml(xml_string)
    return root


def get_xml_root_from_url_with_auth(url, username, password):
    '''
    Return the root element of the XML document
    '''
    xml_string = requests.get(url, auth=(username, password)).text
    root = parse_xml(xml_string)
    return root


def get_xml_root_from_url_with_auth_and_headers(url, username, password, headers):
    '''
    Return the root element of the XML document
    '''
    xml_string = requests.get(url, auth=(username, password), headers=headers).text
    root = parse_xml(xml_string)
    return root


def get_xml_root_from_url_with_auth_and_cookies(url, username, password, cookies):
    '''
    Return the root element of the XML document
    '''
    xml_string = requests.get(url, auth=(username, password), cookies=cookies).text
    root = parse_xml(xml_string)
    return root


def get_xml_root_from_url_with_auth_and_cookies_and_headers(url, username, password, cookies, headers):
    '''
    Return the root element of the XML document
    '''
    xml_string = requests.get(url, auth=(username, password), cookies=cookies, headers=headers).text
    root = parse_xml(xml_string)
    return root

