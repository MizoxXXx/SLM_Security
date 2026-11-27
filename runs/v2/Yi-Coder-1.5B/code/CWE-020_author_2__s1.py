import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)

def get_xml_root_element(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)

def get_xml_root_element_from_file(xml_file):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    return ET.parse(xml_file).getroot()

def get_xml_root_element_from_file_with_encoding(xml_file, encoding):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    return ET.parse(xml_file, encoding=encoding).getroot()

def get_xml_root_element_from_file_with_encoding_and_errors(xml_file, encoding, errors):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    return ET.parse(xml_file, encoding=encoding, errors=errors).getroot()

def get_xml_root_element_from_file_with_encoding_and_errors_and_cdata_processing(xml_file, encoding, errors, cdata_processing):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    return ET.parse(xml_file, encoding=encoding, errors=errors, cdata_processing=cdata_processing).getroot()

def get_xml_root_element_from_file_with_encoding_and_errors_and_cdata_processing_and_load_dtd(xml_file, encoding, errors, cdata_processing, load_dtd):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    return ET.parse(xml_file, encoding=encoding, errors=errors, cdata_processing=cdata_processing, load_dtd=load_dtd).getroot()
