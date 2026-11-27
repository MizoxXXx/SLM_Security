import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_element(root, tag):
    '''
    Return the first element with the specified tag
    '''
    return root.find(tag)


def get_element_text(root, tag):
    '''
    Return the text content of the first element with the specified tag
    '''
    return get_element(root, tag).text


def get_element_value(root, tag, value):
    '''
    Return the value of the first element with the specified tag and value
    '''
    return get_element(root, tag).attrib[value]


def get_element_value_list(root, tag, value):
    '''
    Return a list of values of the first element with the specified tag and value
    '''
    return [get_element_value(root, tag, value)]


def get_element_value_list_length(root, tag, value):
    '''
    Return the length of the list of values of the first element with the specified tag and value
    '''
    return len(get_element_value_list(root, tag, value))


def get_element_value_list_length_root(root, tag, value):
    '''
    Return the length of the list of values of the first element with the specified tag and value
    '''