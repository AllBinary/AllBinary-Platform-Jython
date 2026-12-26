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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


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
    @java_hints(documentString="str")
    def convertDocumentToNodeString(documentString):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        documentString = DocumentToNode.remove(documentString, DocumentToNode.XMLJSPROOTSTART, DocumentToNode.XMLEND)
        documentString = DocumentToNode.remove(documentString, DocumentToNode.XMLJSPROOTENDSTART, DocumentToNode.XMLEND)
        replaceXmlRoot = Replace(DocumentToNode.XMLROOT, StringUtil.getInstance().EMPTY_STRING)
        return replaceXmlRoot.all(documentString)
    

    @staticmethod
    @java_hints(documentString="str")
    def removeXmlDefinitionFromDocumentString(documentString):
        return DocumentToNode.remove(documentString, DocumentToNode.XMLROOTSTART, DocumentToNode.XMLROOTEND)
    

    @staticmethod
    @java_hints(documentString="str", start="str", end="str")
    def remove(documentString, start, end):
        startIndex = 0
        while ([startIndex for startIndex in (documentString.find(start),)][0]) != -1:
            if startIndex >= 0:
                endIndex = java_index_of(documentString, end, startIndex)
                if endIndex >= 0:
                    startString = java_substring(documentString, 0, startIndex)
                    resultString = java_substring(documentString, (_jw if [_jw for _jw in (endIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                    return (startString if startString is not None else "null") + (resultString if resultString is not None else "null")
        return documentString
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace


