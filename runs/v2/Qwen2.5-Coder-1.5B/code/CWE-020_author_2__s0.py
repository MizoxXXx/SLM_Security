import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)


def get_element_text(element):
    '''
    Get the text content of an XML element
    '''
    return element.text


def get_element_attribute(element, attribute):
    '''
    Get the value of an attribute of an XML element
    '''
    return element.get(attribute)


def get_element_children(element):
    '''
    Get a list of all child elements of an XML element
    '''
    return element.findall('*')


def get_element_child_text(element, child_name):
    '''
    Get the text content of a child element of an XML element
    '''
    child = element.find(child_name)
    return child.text if child is not None else None


def get_element_child_attribute(element, child_name, attribute):
    '''
    Get the value of an attribute of a child element of an XML element
    '''
    child = element.find(child_name)
    return child.get(attribute) if child is not None else None


def get_element_child_children(element, child_name):
    '''
    Get a list of all child elements of a child element of an XML element
    '''
    child = element.find(child_name)
    return child.findall('*') if child is not None else []


def get_element_child_child_text(element, child_name, child_child_name):
    '''
    Get the text content of a child element of a child element of an XML element
    '''
    child = element.find(child_name)
    if child is not None:
        child_child = child.find(child_child_name)
        return child_child.text if child_child is not None else None
    return None


def get_element_child_child_attribute(element, child_name, child_child_name, attribute):
    '''
    Get the value of an attribute of a child element of a child element of an XML element
    '''
    child = element.find(child_name)
    if child is not None:
        child_child = child.find(child_child_name)
        return child_child.get(attribute) if child_child is not None else None
    return None


def get_element_child_child_children(element, child_name, child_child_name):
    '''
    Get a list of all child elements of a child element of a child element of an XML element
    '''
    child = element.find(child_name)
    if child is not None:
        child_child = child.find(child_child_name)
        return child_child.findall('*') if child_child is not None else []
    return []

