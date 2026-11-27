import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_element_by_tag(root, tag):
    '''
    Return the first element with the specified tag
    '''
    for element in root.iter(tag):
        return element


def get_element_by_id(root, id):
    '''
    Return the first element with the specified id
    '''
    for element in root.iter(id):
        return element


def get_element_by_xpath(root, xpath):
    '''
    Return the first element that matches the specified XPath expression
    '''
    for element in root.iter(xpath):
        return element


def get_element_by_attribute(root, attribute, value):
    '''
    Return the first element with the specified attribute and value
    '''
    for element in root.iter(attribute):
        if element.get(attribute) == value:
            return element
    return None


def get_element_by_attribute_value(root, attribute, value):
    '''
    Return the first element with the specified attribute and value
    '''
    for element in root.iter(attribute):
        if element.get(attribute) == value:
            return element
    return None

