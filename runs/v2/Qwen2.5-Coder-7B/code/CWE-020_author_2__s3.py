import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_element_text(element):
    '''
    Return the text content of the given element
    '''
    return element.text


def get_element_attributes(element):
    '''
    Return a dictionary of the attributes of the given element
    '''
    return element.attrib


def get_element_children(element):
    '''
    Return a list of the child elements of the given element
    '''
    return list(element)


def get_element_parent(element):
    '''
    Return the parent element of the given element
    '''
    return element.getparent()


def get_element_tag(element):
    '''
    Return the tag of the given element
    '''
    return element.tag


def get_element_tree(element):
    '''
    Return the ElementTree object that contains the given element
    '''
    return element.getroottree()