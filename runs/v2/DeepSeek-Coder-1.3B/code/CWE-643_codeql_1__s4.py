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
        return HttpResponse('Missing xpath or xml parameter')
    try:
        xml_doc = etree.parse(StringIO(xml))
        result = xml_doc.xpath(xpath)
        return HttpResponse(result[0].text)
    except Exception as e:
        return HttpResponse(e)