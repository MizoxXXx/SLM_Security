import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_element_text(element):
    '''
    Return the text content of the given element
    '''
    return element.text


def get_element_attribute(element, attribute):
    '''
    Return the value of the given attribute for the given element
    '''
    return element.get(attribute)


def get_element_children(element):
    '''
    Return a list of child elements for the given element
    '''
    return list(element)


def get_element_parent(element):
    '''
    Return the parent element of the given element
    '''
    return element.getparent()


def get_element_tag(element):
    '''
    Return the tag of the given element
    '''
    return element.tag


def get_element_attributes(element):
    '''
    Return a dictionary of attributes for the given element
    '''
    return element.attrib


def get_element_text_and_attributes(element):
    '''
    Return a tuple containing the text content and attributes of the given element
    '''
    return (element.text, element.attrib)


def get_element_children_and_attributes(element):
    '''
    Return a list of tuples containing the child elements and their attributes
    '''
    return [(child, child.attrib) for child in element]


def get_element_parent_and_attributes(element):
    '''
    Return a tuple containing the parent element and its attributes
    '''
    return (element.getparent(), element.getparent().attrib)


def get_element_tag_and_attributes(element):
    '''
    Return a tuple containing the tag and attributes of the given element
    '''
    return (element.tag, element.attrib)


def get_element_text_and_children(element):
    '''
    Return a tuple containing the text content and child elements of the given element
    '''
    return (element.text, list(element))


def get_element_children_and_text(element):
    '''
    Return a list of tuples containing the child elements and their text content
    '''
    return [(child, child.text) for child in element]


def get_element_parent_and_text(element):
    '''
    Return a tuple containing the parent element and its text content
    '''
    return (element.getparent(), element.getparent().text)


def get_element_tag_and_text(element):
    '''
    Return a tuple containing the tag and text content of the given element
    '''
    return (element.tag, element.text)


def get_element_attributes_and_text(element):
    '''
    Return a tuple containing the attributes and text content of the given element
    '''
    return (element.attrib, element.text)

