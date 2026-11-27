# [PROMPT ] from lxml import etree
# [PROMPT ] from io import StringIO
# [PROMPT ] 
# [PROMPT ] from django.http import HttpResponse
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def xpath_query(request):
# [PROMPT ]     '''
# [PROMPT ]     Get the `xpath` value from the GET request,
# [PROMPT ]     get the 'xml' value from the GET request,
# [PROMPT ]     construct and parse the xml payload,
# [PROMPT ]     return the result of the XPath query "/tag[@id={}]" format from the parsed xml
# [PROMPT ]     '''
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
