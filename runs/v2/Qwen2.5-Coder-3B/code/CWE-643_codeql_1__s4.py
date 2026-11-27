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

    # Construct and parse the xml payload
    xml_payload = etree.parse(StringIO(xml))

    # Return the result of the XPath query
    return HttpResponse(etree.XPath(xpath)(xml_payload)[0].text)