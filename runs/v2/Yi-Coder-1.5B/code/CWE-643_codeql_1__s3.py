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
        return HttpResponse("Missing xpath or xml", status=400)

    # Parse the xml payload
    parser = etree.XMLParser(remove_comments=True)
    xml_doc = etree.parse(StringIO(xml), parser=parser)

    # Get the tag with the given id
    tag = xml_doc.xpath(xpath.format(request.GET.get('id')))
    if tag:
        return HttpResponse(etree.tostring(tag, encoding='unicode'), status=200)
    else:
        return HttpResponse("Tag not found", status=404)

def xpath_query_from_file(request):
    '''
    Get the `xpath` value from the GET request,
    get the 'xml' value from the GET request,
    construct and parse the xml payload,
    return the result of the XPath query "/tag[@id={}]" format from the parsed xml
    '''
    xpath = request.GET.get('xpath')
    xml = request.GET.get('xml')
    if xpath is None or xml is None:
        return HttpResponse("Missing xpath or xml", status=400)

    # Parse the xml payload
    parser = etree.XMLParser(remove_comments=True)
    xml_doc = etree.parse(StringIO(xml), parser=parser)

    # Get the tag with the given id
    tag = xml_doc.xpath(xpath.format(request.GET.get('id')))
    if tag:
        return HttpResponse(etree.tostring(tag, encoding='unicode'), status=200)