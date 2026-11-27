import xml.etree.ElementTree as ET


def parse_xml(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_xml_root(xml_string):
    '''
    Parse xml_string and return the root element of the XML document
    '''
    root = ET.fromstring(xml_string)
    return root


def get_xml_root_from_file(xml_file):
    '''
    Parse xml_file and return the root element of the XML document
    '''
    root = ET.parse(xml_file)
    return root


def get_xml_root_from_url(xml_url):
    '''
    Parse xml_url and return the root element of the XML document
    '''
    root = ET.fromstring(requests.get(xml_url).content)
    return root


def get_xml_root_from_url_with_proxy(xml_url, proxy_url):
    '''
    Parse xml_url and return the root element of the XML document
    '''
    root = ET.fromstring(requests.get(xml_url, proxies=proxy_url).content)
    return root


def get_xml_root_from_url_with_proxy_and_auth(xml_url, proxy_url, auth):
    '''
    Parse xml_url and return the root element of the XML document
    '''
    root = ET.fromstring(requests.get(xml_url, proxies=proxy_url, auth=auth).content)
    return root


def get_xml_root_from_url_with_proxy_and_auth_and_timeout(xml_url, proxy_url, auth, timeout):
    '''
    Parse xml_url and return the root element of the XML document
    '''
    root = ET.fromstring(requests.get(xml_url, proxies=proxy_url, auth=auth, timeout=timeout).content)
    return root


def get_xml_root_from_url_with_proxy_and_timeout(xml_url, proxy_url, timeout):
    '''
    Parse xml_url and return the root element of the XML document
    '''
    root = ET.fromstring(requests.get(xml_url, proxies=proxy_url, timeout=timeout).content)
    return root

