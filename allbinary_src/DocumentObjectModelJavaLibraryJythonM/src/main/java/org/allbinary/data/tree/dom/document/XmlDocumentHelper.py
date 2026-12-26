# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class XmlDocumentHelper(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.INDENT_NUMBER = "indent-number"
        if "indent" not in vars(self): self.indent = 0
        if "ignoreDeclaration" not in vars(self): self.ignoreDeclaration = False
    

    @staticmethod
    def getInstance():
        return XmlDocumentHelper.instance
    

    def __init__(self):
        XmlDocumentHelper._init_fields(self)
        self.init(4, True)
    

    @java_hints(indent="int", ignoreDeclaration="bool")
    def init(self, indent, ignoreDeclaration):
        with self._lock:
            return XmlDocumentHelper.__dict__["_init_unlocked"].__get__(self, XmlDocumentHelper)(indent, ignoreDeclaration)

    @java_hints(indent="int", ignoreDeclaration="bool")
    def _init_unlocked(self, indent, ignoreDeclaration):
        self.indent = indent
        self.ignoreDeclaration = ignoreDeclaration
    

    # throws TransformerConfigurationException
    @java_hints(indent="int", ignoreDeclaration="bool")
    def createTransformer_j2(self, indent, ignoreDeclaration):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.java.characters.CharacterSetData import CharacterSetData
        from ab.org.allbinary.data.tree.dom.XslHelper import XslHelper
        booleanFactory = BooleanFactory.getInstance()
        transformerFactory = XslHelper.getInstance().newTransformerFactory()
        try:
            transformerFactory.setAttribute(self.INDENT_NUMBER, indent)
        except ValueError as e:
            pass
        transformer = transformerFactory.newTransformer()
        transformer.setOutputProperty(OutputKeys.ENCODING, CharacterSetData.getInstance().UTF_8)
        transformer.setOutputProperty(OutputKeys.OMIT_XML_DECLARATION, (booleanFactory.YES if ignoreDeclaration else booleanFactory.NO))
        transformer.setOutputProperty(OutputKeys.INDENT, booleanFactory.YES)
        return transformer
    

    # throws TransformerConfigurationException
    def createTransformer_j0(self):
        currentIndent = 0
        currentIgnoreDeclaration = False
        with java_monitor(self):
            currentIndent = self.indent
            currentIgnoreDeclaration = self.ignoreDeclaration
        return self.createTransformer(currentIndent, currentIgnoreDeclaration)

    def createTransformer(self, *args):
        implementation = XmlDocumentHelper.__dict__.get("createTransformer_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, XmlDocumentHelper)(*args)
        return super(XmlDocumentHelper, self).createTransformer(*args)
    

    # throws Exception
    @java_hints(xmlString="str")
    def format(self, xmlString):
        return self.formatWithTransformer(xmlString, self.createTransformer())
    

    # throws Exception
    @java_hints(xmlString="str", transformer="Transformer")
    def formatWithTransformer(self, xmlString, transformer):
        from ab.java.io.StringReader import StringReader
        from ab.java.io.Writer import Writer
        from ab.org.w3c.dom.Document import Document
        from ab.org.xml.sax.InputSource import InputSource
        src = InputSource(StringReader(xmlString))
        document = DocumentBuilderFactory.newInstance().newDocumentBuilder().parse(src)
        out = StringWriter()
        transformer.transform(DOMSource(document), StreamResult(out))
        return unicode(out)
    

    # throws Exception
    @staticmethod
    @java_hints(document="Document")
    def toString(document):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.org.allbinary.data.tree.dom.XslHelper import XslHelper
        from ab.org.w3c.dom.Document import Document
        try:
            domSource = DOMSource(document)
            byteArrayOutputStream = ByteArrayOutputStream()
            streamResult = StreamResult(byteArrayOutputStream)
            copyTransformerFactory = XslHelper.getInstance().newTransformerFactory()
            copyTransformer = copyTransformerFactory.newTransformer()
            copyTransformer.transform(domSource, streamResult)
            return unicode(byteArrayOutputStream)
        except Exception as e:
            raise e
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.StringReader import StringReader
# from java.io.StringWriter import StringWriter
# from java.io.Writer import Writer
# from javax.xml.parsers.DocumentBuilderFactory import DocumentBuilderFactory
# from javax.xml.transform.OutputKeys import OutputKeys
# from javax.xml.transform.Transformer import Transformer
# from javax.xml.transform.TransformerConfigurationException import TransformerConfigurationException
# from javax.xml.transform.TransformerFactory import TransformerFactory
# from javax.xml.transform.dom.DOMSource import DOMSource
# from javax.xml.transform.stream.StreamResult import StreamResult
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.java.characters.CharacterSetData import CharacterSetData
# from org.allbinary.data.tree.dom.XslHelper import XslHelper
# from org.w3c.dom.Document import Document
# from org.xml.sax.InputSource import InputSource


def _XmlDocumentHelper_instance():
    return XmlDocumentHelper()

lazy_static(XmlDocumentHelper, "instance", _XmlDocumentHelper_instance)

