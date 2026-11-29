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
# package org.allbinary.data.tree.dom

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


#import org.allbinary.data.tree.dom.document.DomDocumentHelper;
class XslHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return XslHelper.instance
    

    def __init__(self):
        pass
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def translate_j3_1(self, xsltStreamSource, xmlStreamSource, streamResult):
        from ab.java.io.OutputStream import OutputStream
        try:
            transformerFactory = TransformerFactory.newInstance()
            transformer = transformerFactory.newTransformer(xsltStreamSource)
            transformer.transform(xmlStreamSource, streamResult)
            return streamResult.getOutputStream()
        except Exception as e:
            raise e
    

    # throws Exception
    def translate_j4(self, resolver, xsltStreamSource, xmlStreamSource, streamResult):
        from ab.java.io.OutputStream import OutputStream
        try:
            tFactory = TransformerFactory.newInstance()
            tFactory.setURIResolver(resolver)
            transformer = tFactory.newTransformer(xsltStreamSource)
            transformer.transform(xmlStreamSource, streamResult)
            return streamResult.getOutputStream()
        except Exception as e:
            raise e
    

    # throws Exception
    def translateTemplate(self, templates, xmlStreamSource):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        try:
            outputStream = ByteArrayOutputStream()
            streamResult = StreamResult(outputStream)
            templates.newTransformer().transform(xmlStreamSource, streamResult)
            return unicode(streamResult.getOutputStream())
        except Exception as e:
            raise e
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def translate_j2_1(self, xsltStreamSource, xmlDocument):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.w3c.dom.Document import Document
        try:
            outputStream = ByteArrayOutputStream()
            return unicode(self.translate(xsltStreamSource, StreamSource(StringBufferInputStream(XmlDocumentHelper.toString(xmlDocument))), StreamResult(outputStream)))
        except Exception as e:
            raise e
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def translate_j2_2(self, xsltStreamSource, xmlStreamSource):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        try:
            outputStream = ByteArrayOutputStream()
            return unicode(self.translate(xsltStreamSource, xmlStreamSource, StreamResult(outputStream)))
        except Exception as e:
            raise e
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def translate_j3_2(self, resolver, xsltStreamSource, xmlStreamSource):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        try:
            outputStream = ByteArrayOutputStream()
            return unicode(self.translate(resolver, xsltStreamSource, xmlStreamSource, StreamResult(outputStream)))
        except Exception as e:
            raise e

    def translate(self, *args):
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "StreamSource" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "StreamSource" for base in type(args[1]).__mro__)) and (args[2] is None or any(base.__name__ == "StreamResult" for base in type(args[2]).__mro__)):
            return XslHelper.__dict__["translate_j3_1"].__get__(self, XslHelper)(*args)
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "StreamSource" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "Document" for base in type(args[1]).__mro__)):
            return XslHelper.__dict__["translate_j2_1"].__get__(self, XslHelper)(*args)
        if len(args) == 2:
            return XslHelper.__dict__["translate_j2_2"].__get__(self, XslHelper)(*args)
        if len(args) == 3:
            return XslHelper.__dict__["translate_j3_2"].__get__(self, XslHelper)(*args)
        implementation = XslHelper.__dict__.get("translate_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, XslHelper)(*args)
        return super(XslHelper, self).translate(*args)
    

    # throws Exception
    def export(self, outputFile, xsltFilePath, xmlDocument):
        from ab.java.io.File import File
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.w3c.dom.Document import Document
        try:
            outputFile.createNewFile()
            self.translate(StreamSource(xsltFilePath), StreamSource(StringBufferInputStream(XmlDocumentHelper.toString(xmlDocument))), StreamResult(outputFile))
        except Exception as e:
            raise e
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.File import File
# from java.io.OutputStream import OutputStream
# from java.io.StringBufferInputStream import StringBufferInputStream
# from javax.xml.transform.Templates import Templates
# from javax.xml.transform.Transformer import Transformer
# from javax.xml.transform.TransformerFactory import TransformerFactory
# from javax.xml.transform.URIResolver import URIResolver
# from javax.xml.transform.stream.StreamResult import StreamResult
# from javax.xml.transform.stream.StreamSource import StreamSource
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.w3c.dom.Document import Document


def _XslHelper_instance():
    return XslHelper()

lazy_static(XslHelper, "instance", _XslHelper_instance)

