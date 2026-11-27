import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)


def get_root(root):
    '''
    Return the root element of the XML document
    '''
    return root


def get_attributes(root):
    '''
    Return a dictionary of the attributes of the root element
    '''
    return root.attrib


def get_children(root):
    '''
    Return a list of the children of the root element
    '''
    return root.getchildren()


def get_children_attributes(root):
    '''
    Return a list of dictionaries of the attributes of the children of the root element
    '''
    return [child.attrib for child in root.getchildren()]


def get_children_text(root):
    '''
    Return a list of the text of the children of the root element
    '''
    return [child.text for child in root.getchildren()]


def get_children_text_and_attributes(root):
    '''
    Return a list of tuples of the text and attributes of the children of the root element
    '''
    return [(child.text, child.attrib) for child in root.getchildren()]


def get_children_text_and_children(root):
    '''
    Return a list of tuples of the text and children of the children of the root element
    '''
    return [(child.text, child.getchildren()) for child in root.getchildren()]


def get_children_text_and_children_attributes(root):
    '''
    Return a list of tuples of the text and children attributes of the children of the root element
    '''
    return [(child.text, [child.attrib for child in child.getchildren()]) for child in root.getchildren()]


def get_children_text_and_children_text(root):
    '''
    Return a list of tuples of the text and children text of the children of the root element
    '''
    return [(child.text, [child.text for child in child.getchildren()]) for child in root.getchildren()]


def get_children_text_and_children_text_and_attributes(root):
    '''
    Return a list of tuples of the text and children text and attributes of the children of the root element
    '''