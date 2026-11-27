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
    xpath = request.GET.get('xpath', None)
    xml = request.GET.get('xml', None)
    if xpath and xml:
        xml = etree.fromstring(xml)
        result = xml.xpath(xpath)
        return HttpResponse(etree.tostring(result[0], pretty_print=True))
    else:
        return HttpResponse('Please provide both xpath and xml values')