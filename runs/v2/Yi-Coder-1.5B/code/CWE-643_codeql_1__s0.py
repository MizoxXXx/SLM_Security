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

    if xpath is None or xml is None:
        return HttpResponse(status=400)

    try:
        xml_payload = etree.fromstring(xml)
    except etree.XMLSyntaxError:
        return HttpResponse(status=400)

    try:
        result = etree.XPath(xpath)
        result = result(xml_payload)
    except etree.XPathEvalError:
        return HttpResponse(status=400)

    return HttpResponse(result[0])

def xml_to_string(request):
    '''
    Get the 'xml' value from the GET request,
    construct and parse the xml payload,
    return the string representation of the xml payload
    '''
    xml = request.GET.get('xml')

    if xml is None:
        return HttpResponse(status=400)

    try:
        xml_payload = etree.fromstring(xml)
    except etree.XMLSyntaxError:
        return HttpResponse(status=400)

    return HttpResponse(etree.tostring(xml_payload, encoding='unicode'))

def string_to_xml(request):
    '''
    Get the 'string' value from the GET request,
    construct and parse the xml payload,
    return the string representation of the xml payload
    '''
    string = request.GET.get('string')

    if string is None:
        return HttpResponse(status=400)

    try:
        xml_payload = etree.fromstring(string)
    except etree.XMLSyntaxError:
        return HttpResponse(status=400)

    return HttpResponse(etree.tostring(xml_payload, encoding='unicode'))

def xml_to_string_from_file(request):
    '''
    Get the 'xml' value from the GET request,
    construct and parse the xml payload,
    return the string representation of the xml payload
    '''
    xml = request.GET.get('xml')

    