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
# package org.allbinary.logic.visual.transform

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.visual.transform.BasicTransformerInterface import BasicTransformerInterface


class AbTransformer(BasicTransformerInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "transformInfoInterface" not in vars(self): self.transformInfoInterface = None
        if "inputStream" not in vars(self): self.inputStream = None
        if "uriResolver" not in vars(self): self.uriResolver = None
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        AbTransformer._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
    

    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return self.transformInfoInterface
    

    @java_hints(inputStream="InputStream")
    def setInputStream(self, inputStream):
        from ab.java.io.InputStream import InputStream
        self.inputStream = inputStream
    

    @java_hints(uriResolver="URIResolver")
    def setURIResolver(self, uriResolver):
        self.uriResolver = uriResolver
    

    def getInputStream(self):
        from ab.java.io.InputStream import InputStream
        return self.inputStream
    

    def getURIResolver(self):
        return self.uriResolver
    

    def getStreamSource(self):
        return StreamSource(self.getInputStream())
    

    # throws Exception
    @java_hints(xmlDocumentStr="str")
    def translate(self, xmlDocumentStr):
        from ab.org.allbinary.data.tree.dom.XslHelper import XslHelper
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.generator.TransformInfoObjectConfigGenerator import TransformInfoObjectConfigGenerator
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.generator.TransformInfoObjectConfigGeneratorFactory import TransformInfoObjectConfigGeneratorFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().XMLLOGGING):
                self.logUtil.putF("xml: \n" + (xmlDocumentStr if xmlDocumentStr is not None else "null"), self, "translate(String xmlDocumentStr)")
            if self.getURIResolver() is None:
                raise Exception("No URIResolver")
            result = XslHelper.getInstance().translate(self.getURIResolver(), StreamSource(self.getInputStream()), StreamSource(StringBufferInputStream(xmlDocumentStr)))
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().XSLLOGGING):
                self.logUtil.putF("translated xml: " + (result if result is not None else "null"), self, "translate(String xmlDocumentStr)")
            transformInfoObjectConfigGeneratorInterface = TransformInfoObjectConfigGeneratorFactory.getInstance().getInstance(self.getTransformInfoInterface())
            return transformInfoObjectConfigGeneratorInterface.process(result)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put(self.transformInfoInterface.log(), self, "translate(document)", e)
            raise e
# from java.io.InputStream import InputStream
# from java.io.StringBufferInputStream import StringBufferInputStream
# from javax.xml.transform.URIResolver import URIResolver
# from javax.xml.transform.stream.StreamSource import StreamSource
# from org.allbinary.data.tree.dom.XslHelper import XslHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.info.objectConfig.generator.TransformInfoObjectConfigGenerator import TransformInfoObjectConfigGenerator
# from org.allbinary.logic.visual.transform.info.objectConfig.generator.TransformInfoObjectConfigGeneratorFactory import TransformInfoObjectConfigGeneratorFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


