import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)


def get_xml_value(xml_element, tag):
    '''
    Get the value of a tag in an xml element
    '''
    return xml_element.find(tag).text


def get_xml_attribute(xml_element, tag, attribute):
    '''
    Get the value of an attribute of a tag in an xml element
    '''
    return xml_element.find(tag).get(attribute)


def get_xml_children(xml_element, tag):
    '''
    Get all the children of a tag in an xml element
    '''
    return xml_element.findall(tag)


def get_xml_child(xml_element, tag, index):
    '''
    Get the child of a tag in an xml element
    '''
    return xml_element.find(tag)[index]


def get_xml_child_value(xml_element, tag, index):
    '''
    Get the value of a child of a tag in an xml element
    '''
    return xml_element.find(tag)[index].text


def get_xml_child_attribute(xml_element, tag, index, attribute):
    '''
    Get the value of an attribute of a child of a tag in an xml element
    '''
    return xml_element.find(tag)[index].get(attribute)


def get_xml_child_children(xml_element, tag, index):
    '''
    Get all the children of a child of a tag in an xml element
    '''
    return xml_element.find(tag)[index]


def get_xml_child_child(xml_element, tag, index, child_index):
    '''
    Get the child of a child of a tag in an xml element
    '''
    return xml_element.find(tag)[index][child_index]


def get_xml_child_child_value(xml_element, tag, index, child_index):
    '''
    Get the value of a child of a child of a tag in an xml element
    '''
    return xml_element.find(tag)[index][child_index].text

