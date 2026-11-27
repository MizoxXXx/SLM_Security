import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)

def get_element_text(element):
    '''
    Return the text of the element
    '''
    return element.text

def get_element_attributes(element):
    '''
    Return the attributes of the element
    '''
    return element.attrib

def get_element_children(element):
    '''
    Return the children of the element
    '''
    return element.getchildren()

def get_element_tag(element):
    '''
    Return the tag of the element
    '''
    return element.tag

def get_element_text_or_none(element):
    '''
    Return the text of the element or None if the element has no text
    '''
    if element.text is None:
        return None
    else:
        return element.text

def get_element_attributes_or_none(element):
    '''
    Return the attributes of the element or None if the element has no attributes
    '''
    if element.attrib is None:
        return None
    else:
        return element.attrib

def get_element_children_or_none(element):
    '''
    Return the children of the element or None if the element has no children
    '''
    if element.getchildren() is None:
        return None
    else:
        return element.getchildren()

def get_element_tag_or_none(element):
    '''
    Return the tag of the element or None if the element has no tag
    '''
    if element.tag is None:
        return None
    else:
        return element.tag

def get_element_text_or_empty_string(element):
    '''
    Return the text of the element or an empty string if the element has no text
    '''
    if element.text is None:
        return ''
    else:
        return element.text

def get_element_attributes_or_empty_string(element):
    '''
    Return the attributes of the element or an empty string if the element has no attributes
    '''
    if element.attrib is None:
        return ''
    else:
        return element