import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_child_elements(root, tag):
    '''
    Get all child elements with the specified tag from the root element
    '''
    child_elements = root.findall(tag)
    return child_elements


def get_text_from_element(element):
    '''
    Get the text content of an element
    '''
    text = element.text
    return text


def get_attribute_from_element(element, attribute):
    '''
    Get the value of an attribute from an element
    '''
    attribute_value = element.get(attribute)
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
    text_list = [element.text for element in elements]
    return text_list


def get_all_attributes_from_elements(elements):
    '''
    Get all attributes from a list of elements
    '''
    attributes_list = [element.attrib for element in elements]
    return attributes_list


def get_all_text_from_elements_with_attributes(elements):
    '''
    Get all text content and attributes from a list of elements
    '''
    text_and_attributes_list = []
    for element in elements:
        text = element.text
        attributes = element.attrib
        text_and_attributes_list.append((text, attributes))
    return text_and_attributes_list


def get_all_text_from_elements_with_attributes_and_tags(elements):
    '''
    Get all text content, attributes, and tags from a list of elements
    '''
    text_and_attributes_and_tags_list = []
    for element in elements:
        text = element.text
        attributes = element.attrib
        tag = element.tag
        text_and_attributes_and_tags_list.append((text, attributes, tag))
    return text_and_attributes_and_tags_list


def get_all_text_from_elements_with_attributes_and_tags_and_namespaces(elements):
    '''
    Get all text content, attributes, tags, and namespaces from a list of elements
    '''
    text_and_attributes_and_tags_and_namespaces_list = []
    for element in elements:
        text = element.text
        attributes = element.attrib
        tag = element.tag
        namespace = element.tag.split('}')[0][1:]
        text_and_attributes_and_tags_and_namespaces_list.append((text, attributes, tag, namespace))
    return text_and_attributes_and_tags_and_namespaces_list

