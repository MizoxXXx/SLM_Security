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


def get_xml_root_from_file(xml_file):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    with open(xml_file, 'r') as f:
        xml_string = f.read()
    return ET.fromstring(xml_string)


def get_xml_root_from_file_as_string(xml_file):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    with open(xml_file, 'r') as f:
        xml_string = f.read()
    return ET.fromstring(xml_string)


def get_xml_root_from_file_as_string_with_encoding(xml_file, encoding):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    with open(xml_file, 'r', encoding=encoding) as f:
        xml_string = f.read()
    return ET.fromstring(xml_string)


def get_xml_root_from_file_as_string_with_encoding_and_errors(xml_file, encoding, errors):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    with open(xml_file, 'r', encoding=encoding, errors=errors) as f:
        xml_string = f.read()
    return ET.fromstring(xml_string)


def get_xml_root_from_file_as_string_with_encoding_and_errors_and_newlines(xml_file, encoding, errors, newlines):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    with open(xml_file, 'r', encoding=encoding, errors=errors, newlines=newlines) as f:
        xml_string = f.read