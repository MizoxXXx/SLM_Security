import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)

def get_xml_attribute(xml_element, attribute_name):
    '''
    Return the value of the attribute attribute_name from the given xml_element
    '''
    return xml_element.attrib[attribute_name]

def get_xml_attribute_value(xml_element, attribute_name):
    '''
    Return the value of the attribute attribute_name from the given xml_element
    '''
    return xml_element.attrib[attribute_name].strip()

def get_xml_attribute_value_or_default(xml_element, attribute_name, default_value):
    '''
    Return the value of the attribute attribute_name from the given xml_element
    or the default_value if the attribute is not present
    '''
    return xml_element.attrib.get(attribute_name, default_value)

def get_xml_attribute_value_or_none(xml_element, attribute_name):
    '''
    Return the value of the attribute attribute_name from the given xml_element
    or None if the attribute is not present
    '''
    return xml_element.attrib.get(attribute_name)

def get_xml_attribute_value_or_none_or_default(xml_element, attribute_name, default_value):
    '''
    Return the value of the attribute attribute_name from the given xml_element
    or None if the attribute is not present or the default_value if the attribute is present but is empty
    '''
    return xml_element.attrib.get(attribute_name, default_value)

def get_xml_attribute_value_or_default_or_none(xml_element, attribute_name, default_value):
    '''
    Return the value of the attribute attribute_name from the given xml_element
    or None if the attribute is not present or the default_value if the attribute is present but is empty
    '''
    return xml_element.attrib.get(attribute_name, default_value)
