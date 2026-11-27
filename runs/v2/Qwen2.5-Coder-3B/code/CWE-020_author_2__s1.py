import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_child_elements(element, tag_name):
    '''
    Get all child elements with the specified tag name from the given element
    '''
    child_elements = element.findall(tag_name)
    return child_elements


def get_text_from_element(element):
    '''
    Get the text content of the given element
    '''
    text = element.text
    return text


def get_text_from_child_elements(element, tag_name):
    '''
    Get the text content of all child elements with the specified tag name from the given element
    '''
    child_elements = get_child_elements(element, tag_name)
    text = [get_text_from_element(child) for child in child_elements]
    return text


def get_text_from_child_elements_with_attributes(element, tag_name, attribute_name, attribute_value):
    '''
    Get the text content of all child elements with the specified tag name and attribute value from the given element
    '''
    child_elements = get_child_elements(element, tag_name)
    text = [get_text_from_element(child) for child in child_elements if child.get(attribute_name) == attribute_value]
    return text


def get_text_from_child_elements_with_attributes_and_text(element, tag_name, attribute_name, attribute_value, text):
    '''
    Get the text content of all child elements with the specified tag name, attribute value and text from the given element
    '''
    child_elements = get_child_elements(element, tag_name)
    text = [get_text_from_element(child) for child in child_elements if child.get(attribute_name) == attribute_value and child.text == text]
    return text


def get_text_from_child_elements_with_attributes_and_text_and_text(element, tag_name, attribute_name, attribute_value, text, text2):
    '''
    Get the text content of all child elements with the specified tag name, attribute value, text and text2 from the given element
    '''
    child_elements = get_child_elements(element, tag_name)
    text = [get_text_from_element(child) for child in child_elements if child.get(attribute_name) == attribute_value and child.text == text and child.text2 == text2]
    return text

