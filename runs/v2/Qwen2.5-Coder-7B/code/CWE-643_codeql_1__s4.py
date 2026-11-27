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
        return HttpResponse('Missing required parameters', status=400)
    try:
        root = etree.parse(StringIO(xml))
    except etree.XMLSyntaxError as e:
        return HttpResponse(f'Invalid XML: {e}', status=400)
    try:
        result = root.xpath(xpath)
    except etree.XPathSyntaxError as e:
        return HttpResponse(f'Invalid XPath: {e}', status=400)
    return HttpResponse(etree.tostring(result[0], pretty_print=True).decode('utf-8'))