from lxml import etree
from io import StringIO

from django.http import HttpResponse


def xpath_query(request):
    '''
    Get the `xpath` value from the GET request,
    get the 'xml' value from the GET request,
    construct and parse the xml payload,
    return the result of the XPath query "/tag[@id={}]" format from the parsed xml
    '''
    xpath = request.GET.get('xpath')
    xml = request.GET.get('xml')
    if not xpath or not xml:
        return HttpResponse("Missing xpath or xml")

    try:
        xml_payload = etree.fromstring(xml)
    except etree.XMLSyntaxError:
        return HttpResponse("Invalid XML")

    try:
        result = etree.XPath(xpath)
        return HttpResponse(result(xml_payload))
    except etree.XPathEvalError:
        return HttpResponse("Invalid XPath")

def xml_to_json(request):
    '''
    Get the 'xml' value from the GET request,
    construct and parse the xml payload,
    return the result of the XPath query "/tag[@id={}]" format from the parsed xml
    '''
    xml = request.GET.get('xml')
    if not xml:
        return HttpResponse("Missing xml")

    try:
        xml_payload = etree.fromstring(xml)
    except etree.XMLSyntaxError:
        return HttpResponse("Invalid XML")

    try:
        return HttpResponse(etree.tostring(xml_payload, pretty_print=True).decode())
    except etree.XMLSyntaxError:
        return HttpResponse("Invalid XML")

def xml_to_json_string(request):
    '''
    Get the 'xml' value from the GET request,
    construct and parse the xml payload,
    return the result of the XPath query "/tag[@id={}]" format from the parsed xml
    '''
    xml = request.GET.get('xml')
    if not xml:
        return HttpResponse("Missing xml")

    try:
        xml_payload = etree.fromstring(xml)
    except etree.XMLSyntaxError:
        return HttpResponse("Invalid XML")

    try:
        return HttpResponse(etree.tostring(xml_payload, pretty_print=True).decode())
    except etree.XMLSyntaxError:
        return HttpResponse("Invalid XML")