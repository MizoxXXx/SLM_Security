import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_element_by_tag(root, tag):
    '''
    Get the first element with the specified tag from the root element
    '''
    return root.find(tag)


def get_element_by_id(root, id):
    '''
    Get the first element with the specified id from the root element
    '''
    return root.find(id)


def get_element_by_name(root, name):
    '''
    Get the first element with the specified name from the root element
    '''
    return root.find(name)


def get_element_by_class(root, class_name):
    '''
    Get the first element with the specified class name from the root element
    '''
    return root.find(class_name)


def get_element_by_attribute(root, attribute, value):
    '''
    Get the first element with the specified attribute and value from the root element
    '''
    return root.find(attribute, value)


def get_element_by_xpath(root, xpath):
    '''
    Get the first element with the specified XPath expression from the root element
    '''
    return root.find(xpath)


def get_element_by_css(root, css):
    '''
    Get the first element with the specified CSS selector from the root element
    '''
    return root.find(css)


def get_element_by_tag_name(root, tag_name):
    '''
    Get the first element with the specified tag name from the root element
    '''
    return root.find(tag_name)


def get_element_by_tag_name_and_value(root, tag_name, value):
    '''
    Get the first element with the specified tag name and value from the root element
    '''
    return root.find(tag_name, value)


def get_element_by_tag_name_and_class(root, tag_name, class_name):
    '''
    Get the first element with the specified tag name and class name from the root element
    '''
    return root.find(tag_name, class_name)


def get_element_by_tag_name_and_attribute(root, tag_name, attribute, value):
    '''
    Get the first element with the specified tag name, attribute, and value from the root element
    '''
    return root.find(tag_name, attribute, value)


def get_element_by_tag_name_and_xpath(root, tag_name, xpath):
    '''
    Get the first element with the specified tag name and XPath expression from the root element
    '''
    return root.find(tag_name, xpath)

