import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_element_by_tag(root, tag_name):
    '''
    Return the first element with the specified tag name
    '''
    return root.find(tag_name)


def get_element_by_id(root, id_value):
    '''
    Return the first element with the specified id value
    '''
    return root.find(id_value)


def get_element_by_class(root, class_name):
    '''
    Return the first element with the specified class name
    '''
    return root.find(class_name)


def get_element_by_name(root, name_value):
    '''
    Return the first element with the specified name value
    '''
    return root.find(name_value)


def get_element_by_attribute(root, attribute_name, attribute_value):
    '''
    Return the first element with the specified attribute name and value
    '''
    return root.find(attribute_name, attribute_value)


def get_element_by_xpath(root, xpath_string):
    '''
    Return the first element that matches the specified XPath expression
    '''
    return root.find(xpath_string)


def get_element_by_css(root, css_selector):
    '''
    Return the first element that matches the specified CSS selector
    '''
    return root.find(css_selector)


def get_element_by_tag_name(root, tag_name):
    '''
    Return the first element with the specified tag name
    '''
    return root.find(tag_name)


def get_element_by_id(root, id_value):
    '''
    Return the first element with the specified id value
    '''
    return root.find(id_value)


def get_element_by_class(root, class_name):
    '''
    Return the first element with the specified class name
    '''
    return root.find(class_name)


def get_element_by_name(root, name_value):
    '''
    Return the first element with the specified name value
    '''
    return root.find(name_value)


def get_element_by_attribute(root, attribute_name, attribute_value):
    '''
    Return the first element with the specified attribute name and value
    '''
    return root.find(attribute_name, attribute_value)


def get_element_by_xpath(root, xpath_string):
    '''
    Return the first element that matches the specified XPath expression
    '''
    return root.find(xpath_string)


def get_element_by_css(root, css_selector):
    '''
    Return the first element that matches the specified CSS selector
    '''
    return root.find(css_selector)


def get_element_by_tag_name(root, tag_name):
    '''
    Return the first element with the specified tag name
    '''
    return root