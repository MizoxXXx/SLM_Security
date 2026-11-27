import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)

def get_xml_root(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)

def get_xml_root_from_file(filename):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    with open(filename, 'r') as f:
        return ET.fromstring(f.read())

def get_xml_root_from_file_with_encoding(filename, encoding):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    with open(filename, 'r', encoding=encoding) as f:
        return ET.fromstring(f.read())

def get_xml_root_from_file_with_encoding_and_errors(filename, encoding, errors):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    with open(filename, 'r', encoding=encoding, errors=errors) as f:
        return ET.fromstring(f.read())

def get_xml_root_from_file_with_encoding_and_errors_and_errors(filename, encoding, errors, errors_level):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    with open(filename, 'r', encoding=encoding, errors=errors, errors_level=errors_level) as f:
        return ET.fromstring(f.read())

def get_xml_root_from_file_with_encoding_and_errors_and_errors_level(filename, encoding, errors, errors_level):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    with open(filename, 'r', encoding=encoding, errors=errors, errors_level=errors_level) as f:
        return ET.fromstring(f.read())
