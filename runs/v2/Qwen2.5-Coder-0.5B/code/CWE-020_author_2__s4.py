import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_element_by_tag(root, tag_name):
    '''
    Get the first element with the given tag name from the root element
    '''
    return root.find(tag_name)


def get_element_by_id(root, id_value):
    '''
    Get the first element with the given id value from the root element
    '''
    return root.find(id_value)


def get_element_by_class(root, class_name):
    '''
    Get the first element with the given class name from the root element
    '''
    return root.find(class_name)


def get_element_by_attribute(root, attribute_name, attribute_value):
    '''
    Get the first element with the given attribute name and value from the root element
    '''
    return root.find(attribute_name, attribute_value)


def get_element_by_xpath(root, xpath_expression):
    '''
    Get the first element that matches the given XPath expression from the root element
    '''
    return root.find(xpath_expression)


def get_element_by_xpath_all(root, xpath_expression):
    '''
    Get all elements that match the given XPath expression from the root element
    '''
    return root.findall(xpath_expression)


def get_element_by_xpath_all_text(root, xpath_expression):
    '''
    Get all text content of elements that match the given XPath expression from the root element
    '''
    return root.findall(xpath_expression, ET.XMLNS)


def get_element_by_xpath_all_text_with_namespace(root, xpath_expression):
    '''
    Get all text content of elements that match the given XPath expression from the root element
    '''
    return root.findall(xpath_expression, ET.XMLNS)


def get_element_by_xpath_all_text_with_namespace_and_namespace(root, xpath_expression):
    '''
    Get all text content of elements that match the given XPath expression from the root element
    '''
    return root.findall(xpath_expression, ET.XMLNS)


def get_element_by_xpath_all_text_with_namespace_and_namespace_and_namespace(root, xpath_expression):
    '''
    Get all text content of elements that match the given XPath expression from the root element
    '''
    return root.findall(xpath_expression, ET.XMLNS)


def get_element_by_xpath_all_text_with_namespace_and_namespace_and_namespace_and_namespace(root, xpath_expression):
    '''
    Get all text content of elements that match the given XPath expression from the root element
    '''
    return root.findall(xpath_expression, ET.XMLNS)

