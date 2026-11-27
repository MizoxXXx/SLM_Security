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


def get_element_attribute(element, attribute):
    '''
    Get the value of an attribute of an XML element
    '''
    return element.get(attribute)


def get_element_children(element):
    '''
    Get the child elements of an XML element
    '''
    return list(element)


def get_element_parent(element):
    '''
    Get the parent element of an XML element
    '''
    return element.getparent()


def get_element_tag(element):
    '''
    Get the tag of an XML element
    '''
    return element.tag


def get_element_attributes(element):
    '''
    Get the attributes of an XML element
    '''
    return element.attrib


def get_element_children_by_tag(element, tag):
    '''
    Get the child elements of an XML element with a specific tag
    '''
    return element.findall(tag)


def get_element_children_by_attribute(element, attribute, value):
    '''
    Get the child elements of an XML element with a specific attribute and value
    '''
    return element.findall(".//*[@%s='%s']" % (attribute, value))


def get_element_children_by_tag_and_attribute(element, tag, attribute, value):
    '''
    Get the child elements of an XML element with a specific tag and attribute and value
    '''
    return element.findall(".//%s[@%s='%s']" % (tag, attribute, value))


def get_element_children_by_tag_and_attribute_and_value(element, tag, attribute, value):
    '''
    Get the child elements of an XML element with a specific tag and attribute and value
    '''
    return element.findall(".//%s[@%s='%s']" % (tag, attribute, value))


def get_element_children_by_tag_and_attribute_and_value_and_text(element, tag, attribute, value, text):
    '''
    Get the child elements of an XML element with a specific tag and attribute and value and text
    '''
    return element.findall(".//%s[@%s='%s'][text()='%s']" % (tag, attribute, value, text))


def get_element_children_by_tag_and_attribute_and_value_and_text_and_attribute(element, tag, attribute, value, text, attribute2, value2):
    '''
    Get the child elements of an XML element with a specific tag and attribute and value and text and attribute and value
    '''
    return