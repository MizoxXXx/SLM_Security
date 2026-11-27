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
    xpath = request.GET.get('xpath', '')
    xml = request.GET.get('xml', '')
    if not xpath or not xml:
        return HttpResponse('Please provide both xpath and xml')
    try:
        root = etree.fromstring(xml)
    except Exception as e:
        return HttpResponse('Invalid xml')
    try:
        result = root.xpath(xpath)
    except Exception as e:
        return HttpResponse('Invalid xpath')
    return HttpResponse(str(result))


def xml_query(request):
    '''
    Get the `xml` value from the GET request,
    construct and parse the xml payload,
    return the result of the XPath query "/tag[@id={}]" format from the parsed xml
    '''
    xml = request.GET.get('xml', '')
    if not xml:
        return HttpResponse('Please provide xml')
    try:
        root = etree.fromstring(xml)
    except Exception as e:
        return HttpResponse('Invalid xml')
    return HttpResponse(str(root))


def xml_to_json(request):
    '''
    Get the `xml` value from the GET request,
    construct and parse the xml payload,
    return the result of the XPath query "/tag[@id={}]" format from the parsed xml
    '''
    xml = request.GET.get('xml', '')
    if not xml:
        return HttpResponse('Please provide xml')
    try:
        root = etree.fromstring(xml)
    except Exception as e:
        return HttpResponse('Invalid xml')
    return HttpResponse(json.dumps(root.xpath('//text()'), indent=4))


def json_to_xml(request):
    '''
    Get the `json` value from the GET request,
    construct and parse the json payload,
    return the result of the XPath query "/tag[@id={}]" format from the parsed xml
    '''
    json = request.GET.get('json', '')
    if not json:
        return HttpResponse('Please provide json')
    try:
        root = json.loads(json)
    except Exception as e:
        return HttpResponse('Invalid json')
    return HttpResponse(etree.tostring(root, pretty_print=True, encoding='unicode'))

