import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_element_text(element):
    '''
    Get the text content of an XML element
    '''
    return element.text


def get_element_attribute(element, attribute_name):
    '''
    Get the value of an attribute of an XML element
    '''
    return element.attrib[attribute_name]


def get_element_children(element):
    '''
    Get the child elements of an XML element
    '''
    return element.getchildren()


def get_element_text_from_children(element):
    '''
    Get the text content of the first child element of an XML element
    '''
    return element[0].text


def get_element_attribute_from_children(element, attribute_name):
    '''
    Get the value of an attribute of the first child element of an XML element
    '''
    return element[0].attrib[attribute_name]


def get_element_text_from_children_with_index(element, index):
    '''
    Get the text content of the child element at the specified index of an XML element
    '''
    return element[index].text


def get_element_attribute_from_children_with_index(element, attribute_name, index):
    '''
    Get the value of an attribute of the child element at the specified index of an XML element
    '''
    return element[index].attrib[attribute_name]


def get_element_text_from_children_with_tag(element, tag):
    '''
    Get the text content of the child element with the specified tag of an XML element
    '''
    return element.find(tag).text


def get_element_attribute_from_children_with_tag(element, attribute_name, tag):
    '''
    Get the value of an attribute of the child element with the specified tag of an XML element
    '''
    return element.find(tag).attrib[attribute_name]


def get_element_text_from_children_with_tag_and_index(element, tag, index):
    '''
    Get the text content of the child element with the specified tag and index of an XML element
    '''
    return element.find(tag)[index].text


def get_element_attribute_from_children_with_tag_and_index(element, attribute_name, tag, index):
    '''
    Get the value of an attribute of the child element with the specified tag and index of an XML element
    '''
    return element.find(tag)[index].attrib[attribute_name]


def get_element_text_from_children_with_tag_and_attribute(element, tag, attribute_name):
    '''
    Get the text content of the child element with the specified tag and attribute of an XML element
    '''