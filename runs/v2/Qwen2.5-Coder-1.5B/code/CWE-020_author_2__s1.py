import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)


def get_element_by_tag_name(root, tag_name):
    '''
    Return the first element with the given tag name in the XML document
    '''
    return root.find(tag_name)


def get_element_by_attribute(root, attribute_name, attribute_value):
    '''
    Return the first element with the given attribute name and value in the XML document
    '''
    return root.find(f".//*[@{attribute_name}='{attribute_value}']")


def get_element_by_text(root, text):
    '''
    Return the first element with the given text in the XML document
    '''
    return root.find(f".//text()")


def get_all_elements_by_tag_name(root, tag_name):
    '''
    Return a list of all elements with the given tag name in the XML document
    '''
    return root.findall(tag_name)


def get_all_elements_by_attribute(root, attribute_name, attribute_value):
    '''
    Return a list of all elements with the given attribute name and value in the XML document
    '''
    return root.findall(f".//*[@{attribute_name}='{attribute_value}']")


def get_all_elements_by_text(root, text):
    '''
    Return a list of all elements with the given text in the XML document
    '''
    return root.findall(f".//text()")


def get_text(root, element):
    '''
    Return the text content of the given element
    '''
    return element.text


def get_attribute(root, element, attribute_name):
    '''
    Return the value of the given attribute of the given element
    '''
    return element.get(attribute_name)


def get_attribute_value(root, tag_name, attribute_name):
    '''
    Return the value of the given attribute of the first element with the given tag name in the XML document
    '''
    element = root.find(tag_name)
    return element.get(attribute_name)