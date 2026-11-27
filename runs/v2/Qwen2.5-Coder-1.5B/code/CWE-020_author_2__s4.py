import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)


def get_element_text(element):
    '''
    Return the text content of the given element
    '''
    return element.text


def get_element_attribute(element, attribute):
    '''
    Return the value of the given attribute of the given element
    '''
    return element.get(attribute)


def get_element_child_text(element, child_name):
    '''
    Return the text content of the child element with the given name
    '''
    child = element.find(child_name)
    return child.text if child is not None else None


def get_element_child_attribute(element, child_name, attribute):
    '''
    Return the value of the given attribute of the child element with the given name
    '''
    child = element.find(child_name)
    return child.get(attribute) if child is not None else None


def get_element_child_text_list(element, child_name):
    '''
    Return a list of the text content of the child elements with the given name
    '''
    children = element.findall(child_name)
    return [child.text for child in children]


def get_element_child_attribute_list(element, child_name, attribute):
    '''
    Return a list of the values of the given attribute of the child elements with the given name
    '''
    children = element.findall(child_name)
    return [child.get(attribute) for child in children]