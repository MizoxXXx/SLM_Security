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
    # get the xpath value from the GET request
    xpath = request.GET.get('xpath')

    # get the xml value from the GET request
    xml = request.GET.get('xml')

    # construct and parse the xml payload
    parser = etree.XMLParser(remove_blank_text=True)
    tree = etree.parse(StringIO(xml), parser)

    # return the result of the XPath query "/tag[@id={}]" format from the parsed xml
    return HttpResponse(tree.xpath(xpath)[0].text)