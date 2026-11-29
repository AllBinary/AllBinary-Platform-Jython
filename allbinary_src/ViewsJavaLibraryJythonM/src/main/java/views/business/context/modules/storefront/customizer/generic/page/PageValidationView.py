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
# package views.business.context.modules.storefront.customizer.generic.page

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
from ab.views.business.context.modules.storefront.customizer.generic.page.PageView import PageView


@java_inherited_overloads
class PageValidationView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(PageView, ValidationComponentInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self, transformInfoInterface):
        PageValidationView._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(PageValidationView, self).__init__(transformInfoInterface)
        PageValidationView._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("View Name: " + transformInfoInterface.getName(), self, "PageViewValidation()")
    

    def isValid(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntity import TransformInfoEntity
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder import TransformInfoEntityBuilder
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        from ab.org.allbinary.logic.visual.transform.template.customizer.page.PageValidation import PageValidation
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.title.TitleData import TitleData
        from ab.org.w3c.dom.Document import Document
        from ab.views.business.context.modules.storefront.customizer.CustomizerUtil import CustomizerUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            isValid = True
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.IS_VALID)
            transformInfoEntityInterface = TransformInfoEntityBuilder.getInstance()
            pageObjectConfigInterface = self.getTransformInfoInterface().getObjectConfigInterface()
            allViewsToBeModifiedVector = pageObjectConfigInterface.getGroupTransforms()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Views To Be Modified: " + unicode(allViewsToBeModifiedVector.size()), self, "get(transformInfoInterface)")
            size = allViewsToBeModifiedVector.size()
            for index in range(0, size):
                transformInfoInterface = allViewsToBeModifiedVector.get(index)
                viewNameOfViewToBeModified = transformInfoInterface.getName()
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    stringBuffer = StringMaker()
                    stringBuffer.append(self.getTransformInfoInterface().getName())
                    stringBuffer.append(" is modifying view: ")
                    stringBuffer.append(viewNameOfViewToBeModified)
                    self.logUtil.putF(unicode(stringBuffer), self, "insert()")
                httpTransformInfoInterface = self.getTransformInfoInterface()
                specifiedTransformInfoInterface = transformInfoEntityInterface.get(viewNameOfViewToBeModified, httpTransformInfoInterface.getPropertiesHashMap(), httpTransformInfoInterface.getPageContext())
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    stringBuffer = StringMaker()
                    stringBuffer.append(self.getTransformInfoInterface().getName())
                    stringBuffer.append(" is adding data to view: ")
                    stringBuffer.append(viewNameOfViewToBeModified)
                    self.logUtil.putF(unicode(stringBuffer), self, "insert()")
                hashMap = StdUtil.getInstance().createHashMap()
                title = specifiedTransformInfoInterface.getName().substring(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_length"]).java_length(self.getTransformInfoInterface().getStoreName()))
                if ((title > "index") - (title < "index")) == 0:
                    hashMap.put(TitleData.getInstance().TEXT, unicode(self.getTransformInfoInterface().getStoreName()) + " - Home Page")
                else:
                    hashMap.put(TitleData.getInstance().TEXT, unicode(self.getTransformInfoInterface().getStoreName()) + " -" + title)
                pageValidation = PageValidation(hashMap)
                if java_predicate(pageValidation, "isValid") == False:
                    isValid = False
                if isValid == True:
                    document = DomDocumentHelper.create()
                    document.appendChild(pageValidation.toXmlNode(document))
                    documentString = XmlDocumentHelper.toString(document)
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                        stringBuffer = StringMaker()
                        stringBuffer.append(viewNameOfViewToBeModified)
                        stringBuffer.append(" is changing data in ")
                        stringBuffer.append(unicode(specifiedTransformInfoInterface.getDataFilePath()))
                        stringBuffer.append(" to the following data:\n")
                        stringBuffer.append(documentString)
                        self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
                    CustomizerUtil.getInstance().write(specifiedTransformInfoInterface, documentString)
            return isValid
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to validate", self, self.commonStrings.IS_VALID, e)
            return False
    

    def validationInfo(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntity import TransformInfoEntity
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder import TransformInfoEntityBuilder
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        from ab.org.allbinary.logic.visual.transform.template.customizer.page.PageValidation import PageValidation
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.title.TitleData import TitleData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            transformInfoEntityInterface = TransformInfoEntityBuilder.getInstance()
            objectConfig = self.getTransformInfoInterface().getObjectConfigInterface()
            httpTransformInfoInterface = self.getTransformInfoInterface()
            allViewsToBeModifiedVector = objectConfig.getGroupTransforms()
            size = allViewsToBeModifiedVector.size()
            for index in range(0, size):
                transformInfoInterface = allViewsToBeModifiedVector.get(index)
                viewNameOfViewToBeModified = transformInfoInterface.getName()
                specifiedTransformInfoInterface = transformInfoEntityInterface.get(viewNameOfViewToBeModified, httpTransformInfoInterface.getPropertiesHashMap(), httpTransformInfoInterface.getPageContext())
                hashMap = StdUtil.getInstance().createHashMap()
                title = specifiedTransformInfoInterface.getName().substring(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_length"]).java_length(self.getTransformInfoInterface().getStoreName()))
                if ((title > "index") - (title < "index")) == 0:
                    hashMap.put(TitleData.getInstance().TEXT, unicode(self.getTransformInfoInterface().getStoreName()) + " - Home Page")
                else:
                    hashMap.put(TitleData.getInstance().TEXT, unicode(self.getTransformInfoInterface().getStoreName()) + " -" + title)
                pageValidation = PageValidation(hashMap)
                if java_predicate(pageValidation, "isValid") == False:
                    stringBuffer.append("TransformInfo Name for PageValidation:" + specifiedTransformInfoInterface.getName())
                    stringBuffer.append("PageValidation:" + unicode(hashMap))
                    stringBuffer.append("PageValidation Info:" + unicode(pageValidation.validationInfo()))
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "An auto generated page name was invalid."
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return java_super_call(super(PageValidationView, self), "getTransformInfoInterface")
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.data.tables.transform.info.TransformInfoEntity import TransformInfoEntity
# from org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder import TransformInfoEntityBuilder
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
# from org.allbinary.logic.visual.transform.template.customizer.page.PageValidation import PageValidation
# from org.allbinary.logic.visual.transform.template.customizer.widgets.title.TitleData import TitleData
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from views.business.context.modules.storefront.customizer.CustomizerUtil import CustomizerUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


