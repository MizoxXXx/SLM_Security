import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_element(root, tag):
    '''
    Return the first element with the given tag
    '''
    return root.find(tag)


def get_element_text(root, tag):
    '''
    Return the text content of the first element with the given tag
    '''
    return get_element(root, tag).text


def get_element_value(root, tag, value):
    '''
    Return the value of the first element with the given tag
    '''
    return get_element(root, tag).attrib[value]


def get_element_value_list(root, tag, value):
    '''
    Return a list of values of the first element with the given tag
    '''
    return get_element(root, tag).attrib.values[value]


def get_element_value_list_count(root, tag, value):
    '''
    Return the number of values of the first element with the given tag
    '''
    return len(get_element_value_list(root, tag, value))


def get_element_value_list_count_list(root, tag, value):
    '''
    Return a list of numbers of values of the first element with the given tag
    '''
    return [len(get_element_value_list(root, tag, value))]


def get_element_value_list_count_list_count(root, tag, value):
    '''
    Return the number of numbers of values of the first element with the given tag
    '''
    return len(get_element_value_list_count_list(root, tag, value))


def get_element_value_list_count_list_count_list(root, tag, value):
    '''
    Return a list of numbers of numbers of values of the first element with the given tag
    '''
    return [len(get_element_value_list_count_list(root, tag, value))]


def get_element_value_list_count_list_count_list_count(root, tag, value):
    '''
    Return the number of numbers of numbers of values of the first element with the given tag
    '''
    return len(get_element_value_list_count_list_count_list(root, tag, value))


def get_element_value_list_count_list_count_list_count_list(root, tag, value):
    '''
    Return a list of numbers of numbers of numbers of values of the first element with the given tag
    '''
    return [len(get_element_value_list_count_list_count_list(root, tag, value))]

