import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_element_by_tag(root, tag):
    '''
    Get the first element with the given tag from the root element
    '''
    return root.find(tag)


def get_element_by_id(root, id):
    '''
    Get the element with the given id from the root element
    '''
    return root.find(id)


def get_element_by_name(root, name):
    '''
    Get the element with the given name from the root element
    '''
    return root.find(name)


def get_element_by_class(root, class_name):
    '''
    Get the element with the given class name from the root element
    '''
    return root.find(class_name)


def get_element_by_attr(root, attr, value):
    '''
    Get the element with the given attribute and value from the root element
    '''
    return root.find(attr, value)


def get_element_by_attr_value(root, attr, value):
    '''
    Get the element with the given attribute and value from the root element
    '''
    return root.find(attr, value)


def get_element_by_attr_value(root, attr, value):
    '''
    Get the element with the given attribute and value from the root element
    '''
    return root.find(attr, value)


def get_element_by_attr_value(root, attr, value):
    '''
    Get the element with the given attribute and value from the root element
    '''
    return root.find(attr, value)


def get_element_by_attr_value(root, attr, value):
    '''
    Get the element with the given attribute and value from the root element
    '''
    return root.find(attr, value)


def get_element_by_attr_value(root, attr, value):
    '''
    Get the element with the given attribute and value from the root element
    '''
    return root.find(attr, value)


def get_element_by_attr_value(root, attr, value):
    '''
    Get the element with the given attribute and value from the root element
    '''
    return root.find(attr, value)


def get_element_by_attr_value(root, attr, value):
    '''
    Get the element with the given attribute and value from the root element
    '''
    return root.find(attr, value)


def get_element_by_attr_value(root, attr, value):
    '''
    Get the element with the given attribute and value from the root element
    '''
    return root.find(attr, value)

