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

    if xpath is None or xml is None:
        return HttpResponse("xpath and xml must be provided")

    # construct the xml payload
    payload = StringIO(xml)
    payload.write('<?xml version="1.0"?>\n')
    payload.write('<root>\n')
    payload.write('  <tag id="{}"/>\n'.format(xpath))
    payload.write('</root>\n')
    payload.seek(0)

    # parse the xml payload
    tree = etree.parse(payload)

    # get the result of the XPath query
    result = tree.xpath(xpath)

    # return the result as a string