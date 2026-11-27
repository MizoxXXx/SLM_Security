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
        return HttpResponse('Missing xpath or xml', status=400)

    xml_parser = etree.XMLParser(recover=True)
    xml_tree = etree.parse(StringIO(xml), xml_parser)
    result = xml_tree.xpath(xpath)

    return HttpResponse(result, content_type='text/xml')