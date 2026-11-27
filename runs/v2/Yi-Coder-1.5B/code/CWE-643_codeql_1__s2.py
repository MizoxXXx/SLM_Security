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
    if xpath is None or xml is None:
        return HttpResponse("Missing xpath or xml")

    # construct the xml payload
    payload = StringIO(xml)
    tree = etree.parse(payload)
    root = tree.getroot()

    # get the tag with the specified id
    tag = root.find(xpath)
    if tag is None:
        return HttpResponse("No tag found with the specified id")

    # return the result of the XPath query