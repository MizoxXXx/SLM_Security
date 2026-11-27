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
    # Get the xpath value from the GET request
    xpath = request.GET.get('xpath')

    # Get the xml value from the GET request
    xml = request.GET.get('xml')

    # Construct and parse the xml payload
    xml_payload = etree.fromstring(xml)

    # Return the result of the XPath query "/tag[@id={}]"
    return HttpResponse(etree.xpath(xpath, xml_payload)[0].text)