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
    xml = request.GET.get('xml')
    xpath = request.GET.get('xpath')

    if not xml or not xpath:
        return HttpResponse('Please provide both xml and xpath values')

    xml = etree.fromstring(xml)
    result = xml.xpath(xpath)

    return HttpResponse(result)