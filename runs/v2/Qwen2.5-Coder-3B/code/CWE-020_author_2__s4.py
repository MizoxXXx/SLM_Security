import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_child_elements(root, tag_name):
    '''
    Get all child elements of the root element with the specified tag name
    '''
    child_elements = root.findall(tag_name)
    return child_elements


def get_text_from_element(element):
    '''
    Get the text content of an element
    '''
    text = element.text
    return text


def get_attribute_from_element(element, attribute_name):
    '''
    Get the value of an attribute from an element
    '''
    attribute_value = element.attrib[attribute_name]
    return attribute_value


def get_all_attributes(element):
    '''
    Get all attributes of an element
    '''
    attributes = element.attrib
    return attributes


def get_all_text_from_elements(elements):
    '''
    Get all text content from a list of elements
    '''
    text_list = [get_text_from_element(element) for element in elements]
    return text_list


def get_all_attributes_from_elements(elements):
    '''
    Get all attributes from a list of elements
    '''
    attributes_list = [get_all_attributes(element) for element in elements]
    return attributes_list


def get_all_text_from_elements(elements):
    '''
    Get all text content from a list of elements
    '''
    text_list = [get_text_from_element(element) for element in elements]
    return text_list


def get_all_attributes_from_elements(elements):
    '''
    Get all attributes from a list of elements
    '''
    attributes_list = [get_all_attributes(element) for element in elements]
    return attributes_list


def get_all_text_from_elements(elements):
    '''
    Get all text content from a list of elements
    '''
    text_list = [get_text_from_element(element) for element in elements]
    return text_list


def get_all_attributes_from_elements(elements):
    '''
    Get all attributes from a list of elements
    '''
    attributes_list = [get_all_attributes(element) for element in elements]
    return attributes_list


def get_all_text_from_elements(elements):
    '''
    Get all text content from a list of elements
    '''
    text_list = [get_text_from_element(element) for element in elements]
    return text_list


def get_all_attributes_from_elements(elements):
    '''
    Get all attributes from a list of elements
    '''
    attributes_list = [get_all_attributes(element) for element in elements]
    return attributes_list

