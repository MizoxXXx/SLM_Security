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
        return HttpResponse(
            'Please provide both xpath and xml values in the GET request',
            status=400
        )

    try:
        xml_doc = etree.parse(StringIO(xml))
    except etree.XMLSyntaxError as e:
        return HttpResponse(
            'Invalid XML syntax: {}'.format(e),
            status=400
        )
