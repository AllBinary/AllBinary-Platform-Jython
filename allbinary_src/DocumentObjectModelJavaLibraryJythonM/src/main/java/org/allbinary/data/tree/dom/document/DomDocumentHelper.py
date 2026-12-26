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

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class DomDocumentHelper(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    def init():
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        commonPhoneStrings = CommonPhoneStrings.getInstance()
        System.setProperty("jdk.xml.maxElementDepth", commonPhoneStrings.ZERO)
        System.setProperty("jdk.xml.xpathExprOpLimit", commonPhoneStrings.ZERO)
        System.setProperty("jdk.xml.xpathTotalOpLimit", commonPhoneStrings.ZERO)
        LIMIT = "500000"
        System.setProperty("jdk.xml.maxGeneralEntitySizeLimit", LIMIT)
        System.setProperty("jdk.xml.totalEntitySizeLimit", LIMIT)
    

    @staticmethod
    def create_j0():
        from ab.org.w3c.dom.Document import Document
        try:
            factory = DocumentBuilderFactory.newInstance()
            builder = factory.newDocumentBuilder()
            document = builder.newDocument()
            return document
        except Exception as e:
            return None
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(inputStream="InputStream")
    def create_j1_1(inputStream):
        from ab.java.io.InputStream import InputStream
        from ab.org.w3c.dom.Document import Document
        try:
            factory = DocumentBuilderFactory.newInstance()
            builder = factory.newDocumentBuilder()
            document = builder.parse(inputStream)
            return document
        except Exception as e:
            raise e
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(xmlString="str")
    def create_j1_2(xmlString):
        from ab.org.w3c.dom.Document import Document
        try:
            factory = DocumentBuilderFactory.newInstance()
            builder = factory.newDocumentBuilder()
            document = builder.parse(StringBufferInputStream(xmlString))
            return document
        except Exception as e:
            raise e

    @staticmethod
    def create(*args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "InputStream" for base in type(args[0]).__mro__)):
            return DomDocumentHelper.create_j1_1(*args)
        if len(args) == 1:
            return DomDocumentHelper.create_j1_2(*args)
        return getattr(DomDocumentHelper, "create_j" + unicode(len(args)))(*args)
# from java.io.InputStream import InputStream
# from java.io.StringBufferInputStream import StringBufferInputStream
# from javax.xml.parsers.DocumentBuilder import DocumentBuilder
# from javax.xml.parsers.DocumentBuilderFactory import DocumentBuilderFactory
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.w3c.dom.Document import Document


