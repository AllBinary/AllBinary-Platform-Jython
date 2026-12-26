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
# package views.business.context.modules.storefront.customizer.template

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
from ab.views.business.context.modules.storefront.HttpStoreComponentView import HttpStoreComponentView


#Sets Template Type
@java_inherited_overloads
class InsertCustomizerValidationView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(HttpStoreComponentView, ValidationComponentInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("viewName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "viewName" not in vars(self): self.viewName = None
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        InsertCustomizerValidationView._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(InsertCustomizerValidationView, self).__init__(transformInfoInterface)
        InsertCustomizerValidationView._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("View Name: " + (_js if [_js for _js in (transformInfoInterface.getName(),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
        requestHashMap = RequestParams(self.getPageContext()).toHashMap()
        self.viewName = requestHashMap.get(TransformInfoData.getInstance().NAME)
    

    def isValid(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder import TransformInfoEntityBuilder
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.transform.TransformFactory import TransformFactory
        from ab.org.allbinary.logic.visual.transform.TransformInterface import TransformInterface
        from ab.org.allbinary.logic.visual.transform.info.GeneratorTransformInfoData import GeneratorTransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
        from ab.org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.views.business.context.modules.storefront.customizer.template.objectConfig.InsertTemplateCustomizerTransformInfoObjectConfig import InsertTemplateCustomizerTransformInfoObjectConfig
        from ab.views.business.context.modules.storefront.customizer.template.objectConfig.NoTemplateTransformInfoObjectConfig import NoTemplateTransformInfoObjectConfig
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Started Validation", self, self.commonStrings.IS_VALID)
            isValid = True
            if StringValidationUtil.getInstance().isEmpty(self.viewName):
                isValid = False
            else:
                objectConfig = NoTemplateTransformInfoObjectConfig(self.getTransformInfoInterface(), self.getTransformInfoInterface().getObjectConfigInterface().toXmlDoc())
                componentVector = objectConfig.getGroupTransforms()
                size = componentVector.size()
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    stringBuffer = StringMaker()
                    stringBuffer.append("Pointing ")
                    stringBuffer.appendint(componentVector.size())
                    stringBuffer.append(" Components")
                    self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
                for index in range(0, size):
                    transformInfo = componentVector.get(index)
                    transformInfoName = transformInfo.getName()
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                        self.logUtil.putF("Setting Template Component with ViewName: " + (transformInfoName if transformInfoName is not None else "null"), self, self.commonStrings.IS_VALID)
                    componentInterface = TransformFactory.getInstance().getInstance(self.abeClientInformation, transformInfoName, self.getTransformInfoInterface())
                    templateViewObjectConfig = InsertTemplateCustomizerTransformInfoObjectConfig(componentInterface.getTransformInfoInterface(), componentInterface.getTransformInfoInterface().getObjectConfigInterface().toXmlDoc())
                    storeName = self.getTransformInfoInterface().getStoreName()
                    endIndex = self.viewName.find(storeName) + len(storeName)
                    storePrepend = java_substring(self.viewName, 0, endIndex)
                    viewNamePostfix = java_substring(self.viewName, endIndex, len(self.viewName))
                    newViewNameStringBuffer = StringMaker()
                    newViewNameStringBuffer.append(storePrepend)
                    commonSeps = CommonSeps.getInstance()
                    transformInfosData = TransformInfosData.getInstance()
                    if transformInfoName.find(transformInfosData.SMALL_PREVIEW) >= 0:
                        newViewNameStringBuffer.append(commonSeps.SPACE)
                        newViewNameStringBuffer.append(transformInfosData.SMALL_PREVIEW)
                    elif transformInfoName.find(transformInfosData.PREVIEW) >= 0:
                        newViewNameStringBuffer.append(commonSeps.SPACE)
                        newViewNameStringBuffer.append(transformInfosData.PREVIEW)
                    newViewNameStringBuffer.append(commonSeps.SPACE)
                    newViewNameStringBuffer.append(viewNamePostfix)
                    if transformInfoName.find(GeneratorTransformInfoData.NAME) >= 0:
                        newViewNameStringBuffer.append(commonSeps.SPACE)
                        newViewNameStringBuffer.append(GeneratorTransformInfoData.NAME)
                    newViewName = unicode(newViewNameStringBuffer)
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                        stringBuffer = StringMaker()
                        stringBuffer.append("Template Component: ")
                        stringBuffer.append(transformInfoName)
                        stringBuffer.append("\n Now Pointing To View Name: ")
                        stringBuffer.append(newViewName)
                        self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
                    templateViewObjectConfig.set(newViewName)
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                        stringBuffer = StringMaker()
                        stringBuffer.append("Template Component: ")
                        stringBuffer.append(transformInfoName)
                        stringBuffer.append("\n with ObjectConfig: ")
                        stringBuffer.append(unicode(templateViewObjectConfig))
                        self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
                    componentInterface.getTransformInfoInterface().setObjectConfigInterface(templateViewObjectConfig)
                    updatedTransformInfoHashMap = componentInterface.getTransformInfoInterface().toHashMap()
                    TransformInfoEntityBuilder.getInstance().update(updatedTransformInfoHashMap)
            return isValid
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to validate", self, self.commonStrings.IS_VALID, e)
            return False
    

    def validationInfo(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            stringBuffer.append("Error: Template Name Is Empty.")
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "Error Getting Validation Info"
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    # throws Exception
    def view(self):
        from ab.views.ValidationOnlyTempUtil import ValidationOnlyTempUtil
        return ValidationOnlyTempUtil.getInstance().view(self)
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return java_super_call(super(InsertCustomizerValidationView, self), "getTransformInfoInterface")
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder import TransformInfoEntityBuilder
# from org.allbinary.logic.communication.http.request.RequestParams import RequestParams
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.TransformFactory import TransformFactory
# from org.allbinary.logic.visual.transform.TransformInterface import TransformInterface
# from org.allbinary.logic.visual.transform.info.GeneratorTransformInfoData import GeneratorTransformInfoData
# from org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
# from org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from views.business.context.modules.storefront.customizer.template.objectConfig.InsertTemplateCustomizerTransformInfoObjectConfig import InsertTemplateCustomizerTransformInfoObjectConfig
# from views.business.context.modules.storefront.customizer.template.objectConfig.NoTemplateTransformInfoObjectConfig import NoTemplateTransformInfoObjectConfig
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from views.ValidationOnlyTempUtil import ValidationOnlyTempUtil


