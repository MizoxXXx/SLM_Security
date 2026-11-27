import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)


def get_root(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)


def get_root_element(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string).getroot()


def get_root_element_text(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string).getroot().text


def get_root_element_text_as_int(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return int(ET.fromstring(xml_string).getroot().text)


def get_root_element_text_as_float(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return float(ET.fromstring(xml_string).getroot().text)


def get_root_element_text_as_bool(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return bool(ET.fromstring(xml_string).getroot().text)


def get_root_element_text_as_list(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string).getroot().text.split(',')


def get_root_element_text_as_dict(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string).getroot().text.split(';')

