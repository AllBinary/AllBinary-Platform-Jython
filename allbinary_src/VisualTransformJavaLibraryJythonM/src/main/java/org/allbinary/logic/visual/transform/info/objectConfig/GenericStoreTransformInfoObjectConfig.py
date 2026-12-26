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
# package org.allbinary.logic.visual.transform.info.objectConfig

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfig import TransformInfoObjectConfig


@java_inherited_overloads
class GenericStoreTransformInfoObjectConfig(TransformInfoObjectConfig):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("abeClientInformation", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None

    def __init__(self, *args):
        if len(args) == 2:
            GenericStoreTransformInfoObjectConfig._constructor2(self, *args)
        elif len(args) == 3:
            GenericStoreTransformInfoObjectConfig._constructor3(self, *args)
        elif len(args) == 4:
            GenericStoreTransformInfoObjectConfig._constructor4(self, *args)
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface")
    def _constructor2(self, abeClientInformation, transformInfoInterface):
        GenericStoreTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(GenericStoreTransformInfoObjectConfig, self).__init__(transformInfoInterface)
        GenericStoreTransformInfoObjectConfig._init_fields(self)
        self.abeClientInformation = abeClientInformation
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface", document="Document")
    def _constructor3(self, abeClientInformation, transformInfoInterface, document):
        GenericStoreTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Document import Document
        super(GenericStoreTransformInfoObjectConfig, self).__init__(transformInfoInterface, document)
        GenericStoreTransformInfoObjectConfig._init_fields(self)
        self.abeClientInformation = abeClientInformation
        self.setDocument(self.generate(self.toXmlDoc()))
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface", name="str", type_="str")
    def _constructor4(self, abeClientInformation, transformInfoInterface, name, type_):
        GenericStoreTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(GenericStoreTransformInfoObjectConfig, self).__init__(transformInfoInterface, name, type_)
        GenericStoreTransformInfoObjectConfig._init_fields(self)
        self.abeClientInformation = abeClientInformation
        self.setDocument(self.generate(self.toXmlDoc()))
    

    # throws Exception
    @java_hints(objectConfigDocument="Document")
    def generate_j1(self, objectConfigDocument):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttp import TransformInfoHttp
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer = StringMaker()
            stringBuffer.append("TransformInfo: ")
            if self.getTransformInfoInterface() is not None:
                stringBuffer.append(self.getTransformInfoInterface().getName())
            else:
                stringBuffer.append("No Owner!?#@")
            self.logUtil.putF(unicode(stringBuffer), self, "generate()")
        transformInfoHttpStoreInterface = self.getTransformInfoInterface()
        objectConfigDocumentString = XmlDocumentHelper.toString(objectConfigDocument)
        replaceHashMap = self.createReplaceHashMap(transformInfoHttpStoreInterface, objectConfigDocumentString)
        return self.generate(objectConfigDocumentString, replaceHashMap)
    

    # throws Exception
    @java_hints(transformInfoHttpStoreInterface="TransformInfoHttp", objectConfigDocumentString="str")
    def createReplaceHashMap(self, transformInfoHttpStoreInterface, objectConfigDocumentString):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttp import TransformInfoHttp
        from ab.org.allbinary.logic.visual.transform.template.util.TransformTemplateCustomizerUtil import TransformTemplateCustomizerUtil
        storeName = transformInfoHttpStoreInterface.getStoreName()
        hashMap = self.createHashMap(transformInfoHttpStoreInterface, objectConfigDocumentString)
        transformInfoObjectConfigData = TransformInfoObjectConfigData.getInstance()
        hashMap.put((transformInfoObjectConfigData.VARKEY if transformInfoObjectConfigData.VARKEY is not None else "null") + (_js if [_js for _js in (StoreFrontData.getInstance().NAME,)][0] is not None else "null"), storeName)
        pageName = TransformTemplateCustomizerUtil.getInstance().getPageNameHack(self.getTransformInfoInterface().getName(), storeName)
        hashMap.put((transformInfoObjectConfigData.VARKEY if transformInfoObjectConfigData.VARKEY is not None else "null") + (_js if [_js for _js in (TransformInfoData.getInstance().PARTIAL,)][0] is not None else "null"), pageName)
        return hashMap
    

    # throws Exception
    @java_hints(transformInfoHttpStoreInterface="TransformInfoHttp", objectConfigDocumentString="str")
    def createHashMap(self, transformInfoHttpStoreInterface, objectConfigDocumentString):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.visual.transform.info.RootTransformInfoData import RootTransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttp import TransformInfoHttp
        from ab.org.allbinary.logic.visual.transform.template.TransformTemplateFactory import TransformTemplateFactory
        from ab.org.allbinary.logic.visual.transform.template.TransformTemplateInterface import TransformTemplateInterface
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        hashMap = StdUtil.getInstance().createHashMap()
        storeName = transformInfoHttpStoreInterface.getStoreName()
        propertiesHashMap = transformInfoHttpStoreInterface.getPropertiesHashMap()
        templateNameOverride = StringUtil.getInstance().getNonNull(propertiesHashMap.get(TransformInfoData.getInstance().PARTIAL))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("TemplateNameOverride: " + (templateNameOverride if templateNameOverride is not None else "null"), self, "generate()")
        templateNameStringBuffer = StringMaker()
        templateNameStringBuffer.append(storeName)
        templateNameStringBuffer.append(templateNameOverride)
        templateNameStringBuffer.append(CommonSeps.getInstance().SPACE)
        templateNameStringBuffer.append(RootTransformInfoData.NAME)
        templateNameKey = (_js if [_js for _js in (TransformInfoObjectConfigData.getInstance().VARKEY,)][0] is not None else "null") + (_js if [_js for _js in (TransformInfoData.getInstance().OWNER,)][0] is not None else "null")
        if objectConfigDocumentString.find(templateNameKey) != -1:
            templateInterface = TransformTemplateFactory.getInstance().getInstance(self.abeClientInformation, unicode(templateNameStringBuffer), transformInfoHttpStoreInterface.getPropertiesHashMap(), transformInfoHttpStoreInterface.getPageContext())
            selectedTemplate = templateInterface.getName()
            hashMap.put(templateNameKey, selectedTemplate)
        return hashMap
    

    # throws Exception
    @java_hints(objectConfigDocumentString="str", hashMap="HashMap")
    def generate_j2(self, objectConfigDocumentString, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        replace = Replace(hashMap)
        newObjectConfigDocument = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(replace.all(objectConfigDocumentString))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Final ObjectConfig: " + (_js if [_js for _js in (XmlDocumentHelper.toString(newObjectConfigDocument),)][0] is not None else "null"), self, "generate()")
        return newObjectConfigDocument

    def generate(self, *args):
        implementation = GenericStoreTransformInfoObjectConfig.__dict__.get("generate_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GenericStoreTransformInfoObjectConfig)(*args)
        return super(GenericStoreTransformInfoObjectConfig, self).generate(*args)
# from java.util.HashMap import HashMap
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.visual.transform.info.RootTransformInfoData import RootTransformInfoData
# from org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
# from org.allbinary.logic.visual.transform.info.TransformInfoHttp import TransformInfoHttp
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.template.TransformTemplateFactory import TransformTemplateFactory
# from org.allbinary.logic.visual.transform.template.TransformTemplateInterface import TransformTemplateInterface
# from org.allbinary.logic.visual.transform.template.util.TransformTemplateCustomizerUtil import TransformTemplateCustomizerUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.w3c.dom.Document import Document
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


