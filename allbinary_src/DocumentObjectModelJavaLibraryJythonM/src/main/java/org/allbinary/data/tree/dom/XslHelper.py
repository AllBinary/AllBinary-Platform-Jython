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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import JavaLambda
import os
import platform
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
# from javax.xml.transform.TransformerFactory import TransformerFactory


#import org.allbinary.data.tree.dom.document.DomDocumentHelper;
class XslHelper(object):
    instance = None
    _lock = threading.RLock()
    class Processor(object):
        QUIXSLT_FACTORY_PROPERTY = "allbinary.xslt.quixslt.factory"
        GAE = None
        JAXP = None
        JDK_XSLTC = None
        SAXON = None
        XALAN = None
        QUIXSLT = None
        _lock = threading.RLock()

        def _init_fields(self):
            if "name" not in vars(self): self.name = None
            if "factory" not in vars(self): self.factory = None
        

        @java_hints(name="str", factory="Supplier[TransformerFactory]")
        def __init__(self, name, factory):
            XslHelper.Processor._init_fields(self)
            self.name = name
            self.factory = factory
        

        @staticmethod
        @java_hints(name="str", factoryClass="str")
        def named(name, factoryClass):
            return XslHelper.Processor(name, JavaLambda(lambda factoryClass=factoryClass: XslHelper.loadFactory(factoryClass)))
        

        @staticmethod
        @java_hints(factoryClass="str")
        def loadFactory(factoryClass):
            return TransformerFactory.newInstance(factoryClass, threading.current_thread().getContextClassLoader())
        

        @staticmethod
        def newQuiXsltFactory():
            factoryClass = java_trim(System.getProperty(XslHelper.Processor.QUIXSLT_FACTORY_PROPERTY, ""))
            if java_predicate(factoryClass, "isEmpty"):
                raise TransformerFactoryConfigurationError("QuiXSLT requires a JAXP adapter on the classpath. Set " + (XslHelper.Processor.QUIXSLT_FACTORY_PROPERTY if XslHelper.Processor.QUIXSLT_FACTORY_PROPERTY is not None else "null") + " to its TransformerFactory class name.")
            return XslHelper.loadFactory(factoryClass)
        

        def newTransformerFactory(self):
            return self.factory.get()
        

        def toString(self):
            return self.name

        def __str__(self):
            return self.toString()
    # Caches a single stylesheet and recompiles it when the selected processor changes. 
    class TemplatesCache(object):
        _lock = threading.RLock()

        def _init_fields(self):
            if "resolver" not in vars(self): self.resolver = None
            if "processor" not in vars(self): self.processor = None
            if "templates" not in vars(self): self.templates = None
        

        @java_hints(resolver="URIResolver")
        def __init__(self, resolver):
            XslHelper.TemplatesCache._init_fields(self)
            self.resolver = resolver
        

        # throws Exception
        @java_hints(stylesheet="Callable[object]")
        def get(self, stylesheet):
            with self._lock:
                return XslHelper.TemplatesCache.__dict__["_get_unlocked"].__get__(self, XslHelper.TemplatesCache)(stylesheet)

        @java_hints(stylesheet="Callable[object]")
        def _get_unlocked(self, stylesheet):
            selected = XslHelper.getInstance().getProcessor()
            if self.templates is None or self.processor is not selected:
                factory = selected.newTransformerFactory()
                factory.setURIResolver(self.resolver)
                self.templates = factory.newTemplates(stylesheet.call())
                self.processor = selected
            return self.templates

    def _init_fields(self):
        self.processor = XslHelper.Processor.JAXP
    

    def getProcessor(self):
        return self.processor
    

    @java_hints(processor="Processor")
    def setProcessor(self, processor):
        self.processor = Objects.requireNonNull(processor)
    

    def newTransformerFactory(self):
        return self.processor.newTransformerFactory()
    

    @staticmethod
    def getInstance():
        return XslHelper.instance
    

    def __init__(self):
        XslHelper._init_fields(self)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(xsltStreamSource="StreamSource", xmlStreamSource="StreamSource", streamResult="StreamResult")
    def translate_j3_1(self, xsltStreamSource, xmlStreamSource, streamResult):
        from ab.java.io.OutputStream import OutputStream
        try:
            transformerFactory = self.newTransformerFactory()
            transformer = transformerFactory.newTransformer(xsltStreamSource)
            transformer.transform(xmlStreamSource, streamResult)
            return streamResult.getOutputStream()
        except Exception as e:
            raise e
    

    # throws Exception
    @java_hints(resolver="URIResolver", xsltStreamSource="StreamSource", xmlStreamSource="StreamSource", streamResult="StreamResult")
    def translate_j4(self, resolver, xsltStreamSource, xmlStreamSource, streamResult):
        from ab.java.io.OutputStream import OutputStream
        try:
            tFactory = self.newTransformerFactory()
            tFactory.setURIResolver(resolver)
            transformer = tFactory.newTransformer(xsltStreamSource)
            transformer.transform(xmlStreamSource, streamResult)
            return streamResult.getOutputStream()
        except Exception as e:
            raise e
    

    # throws Exception
    @java_hints(templates="Templates", xmlStreamSource="StreamSource")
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
    @java_hints(xsltStreamSource="StreamSource", xmlDocument="Document")
    def translate_j2_1(self, xsltStreamSource, xmlDocument):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.w3c.dom.Document import Document
        try:
            outputStream = ByteArrayOutputStream()
            return unicode((getattr(self, "translate_j3_1", self.translate) if type(self).__name__ == "XslHelper" else self.translate)(xsltStreamSource, StreamSource(StringBufferInputStream(XmlDocumentHelper.toString(xmlDocument))), StreamResult(outputStream)))
        except Exception as e:
            raise e
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(xsltStreamSource="StreamSource", xmlStreamSource="StreamSource")
    def translate_j2_2(self, xsltStreamSource, xmlStreamSource):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        try:
            outputStream = ByteArrayOutputStream()
            return unicode((getattr(self, "translate_j3_1", self.translate) if type(self).__name__ == "XslHelper" else self.translate)(xsltStreamSource, xmlStreamSource, StreamResult(outputStream)))
        except Exception as e:
            raise e
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(resolver="URIResolver", xsltStreamSource="StreamSource", xmlStreamSource="StreamSource")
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
        if len(args) == 3:
            return XslHelper.__dict__["translate_j3_2"].__get__(self, XslHelper)(*args)
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "StreamSource" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "Document" for base in type(args[1]).__mro__)):
            return XslHelper.__dict__["translate_j2_1"].__get__(self, XslHelper)(*args)
        if len(args) == 2:
            return XslHelper.__dict__["translate_j2_2"].__get__(self, XslHelper)(*args)
        implementation = XslHelper.__dict__.get("translate_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, XslHelper)(*args)
        return super(XslHelper, self).translate(*args)
    

    # throws Exception
    @java_hints(outputFile="File", xsltFilePath="str", xmlDocument="Document")
    def export(self, outputFile, xsltFilePath, xmlDocument):
        from ab.java.io.File import File
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.w3c.dom.Document import Document
        try:
            outputFile.createNewFile()
            (getattr(self, "translate_j3_1", self.translate) if type(self).__name__ == "XslHelper" else self.translate)(StreamSource(xsltFilePath), StreamSource(StringBufferInputStream(XmlDocumentHelper.toString(xmlDocument))), StreamResult(outputFile))
        except Exception as e:
            raise e
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.File import File
# from java.io.OutputStream import OutputStream
# from java.io.StringBufferInputStream import StringBufferInputStream
# from java.util.Objects import Objects
# from java.util.concurrent.Callable import Callable
# from java.util.function.Supplier import Supplier
# from javax.xml.transform.Source import Source
# from javax.xml.transform.Templates import Templates
# from javax.xml.transform.Transformer import Transformer
# from javax.xml.transform.TransformerFactoryConfigurationError import TransformerFactoryConfigurationError
# from javax.xml.transform.URIResolver import URIResolver
# from javax.xml.transform.stream.StreamResult import StreamResult
# from javax.xml.transform.stream.StreamSource import StreamSource
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.w3c.dom.Document import Document


def _XslHelper_Processor_GAE():
    return XslHelper.named("GAE", "org.apache.xalan.processor.TransformerFactoryImpl")

lazy_static(XslHelper.Processor, "GAE", _XslHelper_Processor_GAE)

def _XslHelper_Processor_JAXP():
    return XslHelper.Processor("JAXP", JavaLambda(TransformerFactory.newInstance))

lazy_static(XslHelper.Processor, "JAXP", _XslHelper_Processor_JAXP)

def _XslHelper_Processor_JDK_XSLTC():
    return XslHelper.named("JDK_XSLTC", "com.sun.org.apache.xalan.internal.xsltc.trax.TransformerFactoryImpl")

lazy_static(XslHelper.Processor, "JDK_XSLTC", _XslHelper_Processor_JDK_XSLTC)

def _XslHelper_Processor_SAXON():
    return XslHelper.named("SAXON", "net.sf.saxon.TransformerFactoryImpl")

lazy_static(XslHelper.Processor, "SAXON", _XslHelper_Processor_SAXON)

def _XslHelper_Processor_XALAN():
    return XslHelper.named("XALAN", "org.apache.xalan.xsltc.trax.TransformerFactoryImpl")

lazy_static(XslHelper.Processor, "XALAN", _XslHelper_Processor_XALAN)

def _XslHelper_Processor_QUIXSLT():
    return XslHelper.Processor("QUIXSLT", JavaLambda(XslHelper.Processor.newQuiXsltFactory))

lazy_static(XslHelper.Processor, "QUIXSLT", _XslHelper_Processor_QUIXSLT)

def _XslHelper_instance():
    return XslHelper()

lazy_static(XslHelper, "instance", _XslHelper_instance)

