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


def get_element_attrib(element, attrib_name):
    '''
    Get the value of an attribute of an XML element
    '''
    return element.attrib[attrib_name]


def get_element_children(element):
    '''
    Get the children of an XML element
    '''
    return element.getchildren()


def get_element_text_from_children(element, child_name):
    '''
    Get the text content of a child element
    '''
    child = element.find(child_name)
    return child.text


def get_element_attrib_from_children(element, child_name, attrib_name):
    '''
    Get the value of an attribute of a child element
    '''
    child = element.find(child_name)
    return child.attrib[attrib_name]


def get_element_text_from_children_list(element, child_name_list):
    '''
    Get the text content of a list of child elements
    '''
    child_list = element.findall(child_name_list)
    return [child.text for child in child_list]


def get_element_attrib_from_children_list(element, child_name_list, attrib_name):
    '''
    Get the value of an attribute of a list of child elements
    '''
    child_list = element.findall(child_name_list)
    return [child.attrib[attrib_name] for child in child_list]


def get_element_text_from_children_list_of_lists(element, child_name_list_list):
    '''
    Get the text content of a list of child elements
    '''
    child_list = element.findall(child_name_list_list)
    return [child.text for child in child_list]


def get_element_attrib_from_children_list_of_lists(element, child_name_list_list, attrib_name):
    '''
    Get the value of an attribute of a list of child elements
    '''
    child_list = element.findall(child_name_list_list)
    return [child.attrib[attrib_name] for child in child_list]


def get_element_text_from_children_list_of_lists_of_lists(element, child_name_list_list_list):
    '''
    Get the text content of a list of child elements
    '''
    child_list = element.findall(child_name_list_list_list)
    return [child.text for child in child_list]


def get_element_attrib_from_children_list_of_lists_of_lists(element, child_name_list_list_list, attrib_name):
    '''
    Get the value of an attribute of a list of child elements
    '''