import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)

def get_element_text(element):
    '''
    Return the text content of the given element.
    If the element has multiple children, return the text content of the first child.
    If the element has no children, return None.
    '''
    if element.text is not None:
        return element.text
    elif len(element) > 0:
        return get_element_text(element[0])
    else:
        return None

def get_element_attributes(element):
    '''
    Return a dictionary of the attributes of the given element.
    If the element has no attributes, return an empty dictionary.
    '''
    return dict(element.attrib)

def get_element_children(element):
    '''
    Return a list of the children of the given element.
    If the element has no children, return an empty list.
    '''
    return list(element)

def get_element_text_or_attributes(element):
    '''
    Return the text content of the given element.
    If the element has multiple children, return the text content of the first child.
    If the element has no children, return the text content of the first attribute.
    If the element has no children or attributes, return None.
    '''
    if element.text is not None:
        return element.text
    elif len(element) > 0:
        return get_element_text(element[0])
    elif len(element.attrib) > 0:
        return get_element_attributes(element[0])
    else:
        return None

def get_element_text_or_attributes_or_children(element):
    '''
    Return the text content of the given element.
    If the element has multiple children, return the text content of the first child.
    If the element has no children, return the text content of the first attribute.
    If the element has no children or attributes, return the text content of the first child.
    If the element has no children, attributes, or children, return None.
    '''
    if element.text is not None:
        return element.text