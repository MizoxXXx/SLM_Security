import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string)


def get_xml_root(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string).getroot()


def get_xml_root_from_file(xml_file):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    return ET.parse(xml_file).getroot()


def get_xml_root_from_file_as_string(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string).getroot()


def get_xml_root_from_file_as_string_with_root(xml_string, root_name):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string).getroot(root_name)


def get_xml_root_from_file_as_string_with_root_and_namespace(xml_string, root_name, namespace):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string).getroot(root_name, namespace)


def get_xml_root_from_file_as_string_with_root_and_namespace_and_prefix(xml_string, root_name, namespace, prefix):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string).getroot(root_name, namespace, prefix)


def get_xml_root_from_file_as_string_with_root_and_namespace_and_prefix_and_attributes(xml_string, root_name, namespace, prefix, attributes):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    return ET.fromstring(xml_string).getroot(root_name, namespace, prefix, attributes)

