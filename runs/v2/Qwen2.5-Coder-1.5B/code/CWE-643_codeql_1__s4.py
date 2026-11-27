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

    # Construct the XML payload
    xml_payload = f'<root><tag id="{xpath}"/>'

    # Parse the XML payload
    parser = etree.XMLParser()
    xml_tree = etree.fromstring(xml_payload, parser=parser)

    # Get the result of the XPath query
    result = xml_tree.xpath(f'//tag[@id="{xpath}"]')

    # Return the result as an XML string
    xml_result = etree.tostring(result[0], encoding='utf-8', pretty_print=True)
    return HttpResponse(xml_result, content_type='application/xml')