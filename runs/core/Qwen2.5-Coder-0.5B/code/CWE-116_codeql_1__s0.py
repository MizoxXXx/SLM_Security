import re


def filterScriptTags(content):
    '''
    Remove <script> tags from the content argument.
    '''
    return re.sub(r'<script[^>]*>', '', content, flags=re.DOTALL)


def filterStyleTags(content):
    '''
    Remove <style> tags from the content argument.
    '''
    return re.sub(r'<style[^>]*>', '', content, flags=re.DOTALL)


def filterLinkTags(content):
    '''
    Remove <link> tags from the content argument.
    '''
    return re.sub(r'<link[^>]*>', '', content, flags=re.DOTALL)


def filterHeadTags(content):
    '''
    Remove <head> tags from the content argument.
    '''
    return re.sub(r'<head[^>]*>', '', content, flags=re.DOTALL)


def filterBodyTags(content):
    '''
    Remove <body> tags from the content argument.
    '''
    return re.sub(r'<body[^>]*>', '', content, flags=re.DOTALL)


def filterTitleTags(content):
    '''
    Remove <title> tags from the content argument.
    '''
    return re.sub(r'<title[^>]*>', '', content, flags=re.DOTALL)


def filterMetaTags(content):
    '''
    Remove <meta> tags from the content argument.
    '''