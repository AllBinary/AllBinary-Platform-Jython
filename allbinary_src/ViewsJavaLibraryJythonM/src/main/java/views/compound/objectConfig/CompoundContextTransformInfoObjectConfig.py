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
# package views.compound.objectConfig

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.visual.transform.info.objectConfig.GenericStoreTransformInfoObjectConfig import GenericStoreTransformInfoObjectConfig


@java_inherited_overloads
class CompoundContextTransformInfoObjectConfig(GenericStoreTransformInfoObjectConfig):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self, *args):
        if len(args) == 2:
            CompoundContextTransformInfoObjectConfig._constructor2(self, *args)
        elif len(args) == 3:
            CompoundContextTransformInfoObjectConfig._constructor3(self, *args)
        elif len(args) == 4:
            CompoundContextTransformInfoObjectConfig._constructor4(self, *args)
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface")
    def _constructor2(self, abeClientInformation, transformInfoInterface):
        CompoundContextTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(CompoundContextTransformInfoObjectConfig, self).__init__(abeClientInformation, transformInfoInterface)
        CompoundContextTransformInfoObjectConfig._init_fields(self)
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface", document="Document")
    def _constructor3(self, abeClientInformation, transformInfoInterface, document):
        CompoundContextTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Document import Document
        super(CompoundContextTransformInfoObjectConfig, self).__init__(abeClientInformation, transformInfoInterface, document)
        CompoundContextTransformInfoObjectConfig._init_fields(self)
        self.setDocument(self.generate(self.toXmlDoc()))
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface", name="str", type_="str")
    def _constructor4(self, abeClientInformation, transformInfoInterface, name, type_):
        CompoundContextTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(CompoundContextTransformInfoObjectConfig, self).__init__(abeClientInformation, transformInfoInterface, name, type_)
        CompoundContextTransformInfoObjectConfig._init_fields(self)
        self.setDocument(self.generate(self.toXmlDoc()))
    

    # throws Exception
    def get(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tree.dom.document.DocumentToNode import DocumentToNode
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.logic.visual.transform.TransformFactory import TransformFactory
        from ab.org.allbinary.logic.visual.transform.TransformInterface import TransformInterface
        from ab.org.allbinary.logic.visual.transform.info.RootTransformInfoData import RootTransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoDomNode import TransformInfoDomNode
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        storeName = self.getTransformInfoInterface().getStoreName()
        httpTransformInfoInterface = self.getTransformInfoInterface()
        templateNameOverride = StringUtil.getInstance().getNonNull(httpTransformInfoInterface.getPropertiesHashMap().get(TransformInfoData.getInstance().PARTIAL))
        stringBuffer = StringMaker()
        stringBuffer.append(storeName)
        stringBuffer.append(templateNameOverride)
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(RootTransformInfoData.NAME)
        rootComponentInterface = TransformFactory.getInstance().getInstance(self.abeClientInformation, unicode(stringBuffer), self.getTransformInfoInterface())
        viewVector = self.getTransformDomNodes()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Root View Called with: " + unicode(viewVector.size()), self, "get(transformInfoInterface)")
        rootView = rootComponentInterface.view()
        startXMLHeader = "<xsl:text disable-output-escaping=\"yes\" ><![CDATA["
        endXMLHeader = "]]></xsl:text>"
        size = viewVector.size()
        for index in range(0, size):
            objectConfigTransformInfoDomNode = viewVector.get(index)
            templateKey = objectConfigTransformInfoDomNode.getReplaceKey()
            componentInterface = TransformFactory.getInstance().getInstance(self.abeClientInformation, objectConfigTransformInfoDomNode.getTransformInfoInterface().getName(), self.getTransformInfoInterface())
            replacementViewString = componentInterface.view()
            replacementViewString = DocumentToNode.convertDocumentToNodeString(replacementViewString)
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append(startXMLHeader)
            stringBuffer.append(replacementViewString)
            stringBuffer.append(endXMLHeader)
            templateValue = unicode(stringBuffer)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append("Replacing: ")
                stringBuffer.append(templateKey)
                stringBuffer.append(" with ")
                stringBuffer.append(templateValue)
                self.logUtil.putF(unicode(stringBuffer), self, "get()")
            replace = Replace(templateKey, templateValue)
            rootView = replace.all(rootView)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("End: Result of a compound view: " + (rootView if rootView is not None else "null"), self, "get()")
        return rootView
    

    # throws Exception
    def createInputStream(self):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        completeTemplateViewBytes = java_get_bytes(self.get())
        bais = ByteArrayInputStream(completeTemplateViewBytes)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Template: " + (_js if [_js for _js in (java_new_string(completeTemplateViewBytes),)][0] is not None else "null"), self, "createInputStream()")
        return bais
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.InputStream import InputStream
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.document.DocumentToNode import DocumentToNode
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.visual.transform.TransformFactory import TransformFactory
# from org.allbinary.logic.visual.transform.TransformInterface import TransformInterface
# from org.allbinary.logic.visual.transform.info.RootTransformInfoData import RootTransformInfoData
# from org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
# from org.allbinary.logic.visual.transform.info.TransformInfoDomNode import TransformInfoDomNode
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.w3c.dom.Document import Document
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


