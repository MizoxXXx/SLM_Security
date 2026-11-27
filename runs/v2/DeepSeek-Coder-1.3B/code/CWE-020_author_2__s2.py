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


def get_xml_root_from_file(file_path):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    with open(file_path, 'r') as f:
        return ET.fromstring(f.read())


def get_xml_root_from_file_path(file_path):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    with open(file_path, 'r') as f:
        return ET.fromstring(f.read())


def get_xml_root_from_file_path_with_encoding(file_path, encoding):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    with open(file_path, 'r', encoding=encoding) as f:
        return ET.fromstring(f.read())


def get_xml_root_from_file_path_with_encoding_and_errors(file_path, encoding, errors):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    with open(file_path, 'r', encoding=encoding, errors=errors) as f:
        return ET.fromstring(f.read())


def get_xml_root_from_file_path_with_encoding_and_errors_and_newlines(file_path, encoding, errors, newlines):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    with open(file_path, 'r', encoding=encoding, errors=errors, newlines=newlines) as f:
        return ET.fromstring(f.read())

