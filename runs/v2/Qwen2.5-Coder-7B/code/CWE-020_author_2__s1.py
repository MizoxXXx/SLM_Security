import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_text(element):
    '''
    Return the text content of the given element
    '''
    return element.text


def get_attributes(element):
    '''
    Return a dictionary of the attributes of the given element
    '''
    return element.attrib


def get_children(element):
    '''
    Return a list of the child elements of the given element
    '''
    return list(element)


def get_parent(element):
    '''
    Return the parent element of the given element
    '''
    return element.getparent()