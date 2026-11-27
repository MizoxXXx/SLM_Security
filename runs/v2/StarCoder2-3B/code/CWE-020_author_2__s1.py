import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)


def get_xml_element_text(element, tag):
    '''
    Get the text of the first child element with tag tag
    '''
    return element.find(tag).text


def get_xml_element_attribute(element, tag, attribute):
    '''
    Get the attribute of the first child element with tag tag
    '''
    return element.find(tag).get(attribute)


def get_xml_element_children(element, tag):
    '''
    Get the children of the first child element with tag tag
    '''
    return element.find(tag).getchildren()


def get_xml_element_children_text(element, tag):
    '''
    Get the text of the children of the first child element with tag tag
    '''
    return [child.text for child in element.find(tag).getchildren()]


def get_xml_element_children_attribute(element, tag, attribute):
    '''
    Get the attribute of the children of the first child element with tag tag
    '''
    return [child.get(attribute) for child in element.find(tag).getchildren()]


def get_xml_element_children_children(element, tag, child_tag):
    '''
    Get the children of the children of the first child element with tag tag
    '''
    return [child.getchildren() for child in element.find(tag).getchildren()]


def get_xml_element_children_children_text(element, tag, child_tag):
    '''
    Get the text of the children of the children of the first child element with tag tag
    '''
    return [[child.text for child in child_element.getchildren()] for child_element in element.find(tag).getchildren()]


def get_xml_element_children_children_attribute(element, tag, child_tag, attribute):
    '''
    Get the attribute of the children of the children of the first child element with tag tag
    '''
    return [[child.get(attribute) for child in child_element.getchildren()] for child_element in element.find(tag).getchildren()]

