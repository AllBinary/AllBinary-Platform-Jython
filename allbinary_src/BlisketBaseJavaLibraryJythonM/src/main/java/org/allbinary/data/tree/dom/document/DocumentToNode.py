# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.data.tree.dom.document

from __future__ import absolute_import, division, print_function, unicode_literals



class DocumentToNode(object):
    XMLROOT = "<?xml version=\"1.0\" encoding=\"UTF-8\"?>"
    XMLROOTSTART = "<?xml"
    XMLROOTEND = "?>"
    XMLJSPROOTSTART = "<jsp:root"
    XMLEND = ">"
    XMLJSPROOTENDSTART = "</jsp:root"
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    def convertDocumentToNodeString(documentString):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        documentString = DocumentToNode.remove(documentString, DocumentToNode.XMLJSPROOTSTART, DocumentToNode.XMLEND)
        documentString = DocumentToNode.remove(documentString, DocumentToNode.XMLJSPROOTENDSTART, DocumentToNode.XMLEND)
        replaceXmlRoot = Replace(DocumentToNode.XMLROOT, StringUtil.getInstance().EMPTY_STRING)
        return replaceXmlRoot.all(documentString)
    

    @staticmethod
    def removeXmlDefinitionFromDocumentString(documentString):
        return DocumentToNode.remove(documentString, DocumentToNode.XMLROOTSTART, DocumentToNode.XMLROOTEND)
    

    @staticmethod
    def remove(documentString, start, end):
        startIndex = 0
        while True:
            startIndex = documentString.find(start)
            if not ((startIndex) != -1): break
            if startIndex >= 0:
                endIndex = documentString.find(end, startIndex)
                if endIndex >= 0:
                    startString = documentString[0:startIndex]
                    resultString = documentString[endIndex + 1:]
                    return startString + resultString
        return documentString
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace


