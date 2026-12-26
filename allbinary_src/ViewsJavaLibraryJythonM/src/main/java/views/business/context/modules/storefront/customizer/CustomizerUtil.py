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
# package views.business.context.modules.storefront.customizer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CustomizerUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return CustomizerUtil.instance
    

    def __init__(self):
        CustomizerUtil._init_fields(self)
    

    # throws Exception
    @java_hints(customizerTransformInfoInterface="TransformInfoInterface", transformInfoInterface="TransformInfoInterface")
    def getTransformInfoInterfaceToCustomize(self, customizerTransformInfoInterface, transformInfoInterface):
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntity import TransformInfoEntity
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder import TransformInfoEntityBuilder
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("View Name: " + (_js if [_js for _js in (customizerTransformInfoInterface.getName(),)][0] is not None else "null"), self, "getTransformInfoInterfaceToCustomize()")
        transformInfoEntityInterface = TransformInfoEntityBuilder.getInstance()
        viewName = transformInfoInterface.getName()
        httpTransformInfoInterface = customizerTransformInfoInterface
        customizedTransformInfoInterface = transformInfoEntityInterface.get(viewName, httpTransformInfoInterface.getPropertiesHashMap(), httpTransformInfoInterface.getPageContext())
        return customizedTransformInfoInterface
    

    # throws Exception
    @java_hints(customizerTransformInfoInterface="TransformInfoInterface", transformInfoInterface="TransformInfoInterface")
    def getTransformInfoObjectConfigComponentNodesToCustomize(self, customizerTransformInfoInterface, transformInfoInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntity import TransformInfoEntity
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder import TransformInfoEntityBuilder
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("View Name: " + (_js if [_js for _js in (customizerTransformInfoInterface.getName(),)][0] is not None else "null"), self, "getTransformInfoObjectConfigComponentNodesToCustomize()")
        transformInfoEntityInterface = TransformInfoEntityBuilder.getInstance()
        viewName = transformInfoInterface.getName()
        httpTransformInfoInterface = customizerTransformInfoInterface
        customizedTransformInfoInterface = transformInfoEntityInterface.get(viewName, httpTransformInfoInterface.getPropertiesHashMap(), httpTransformInfoInterface.getPageContext())
        return self.getTransformInfoObjectConfigComponentNodes(customizedTransformInfoInterface)
    

    # throws Exception
    @java_hints(transformInfoInterface="TransformInfoInterface")
    def getTransformInfoObjectConfigComponentNodes(self, transformInfoInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("View Name: " + (_js if [_js for _js in (transformInfoInterface.getName(),)][0] is not None else "null"), self, "getTransformInfoObjectConfigComponentNodes()")
        transformInfoObjectConfigInterface = transformInfoInterface.getObjectConfigInterface()
        return transformInfoObjectConfigInterface.getTransforms()
    

    # throws Exception
    @java_hints(transformInfoInterface="TransformInfoInterface")
    def getTransformInfoObjectConfigGroupComponentNodes(self, transformInfoInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("View Name: " + (_js if [_js for _js in (transformInfoInterface.getName(),)][0] is not None else "null"), self, "getTransformInfoObjectConfigComponentNodes()")
        transformInfoObjectConfigInterface = transformInfoInterface.getObjectConfigInterface()
        return transformInfoObjectConfigInterface.getGroupTransforms()
    

    # throws Exception
    @java_hints(transformInfoInterface="TransformInfoInterface", domNodeInterface="DomNodeInterface")
    def insert(self, transformInfoInterface, domNodeInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntity import TransformInfoEntity
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder import TransformInfoEntityBuilder
        from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("View Name: " + (_js if [_js for _js in (transformInfoInterface.getName(),)][0] is not None else "null"), self, "insert()")
        transformInfoEntityInterface = TransformInfoEntityBuilder.getInstance()
        allViewsToBeModified = self.getTransformInfoObjectConfigGroupComponentNodes(transformInfoInterface)
        document = DomDocumentHelper.create()
        document.appendChild(domNodeInterface.toXmlNode(document))
        documentString = XmlDocumentHelper.toString(document)
        stringBuffer = StringMaker()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer.append("Total Views For Modification: ")
            stringBuffer.appendint(allViewsToBeModified.size())
            stringBuffer.append(" New Xml/Data: ")
            stringBuffer.append(documentString)
            self.logUtil.putF(unicode(stringBuffer), self, "insert()")
        transformInfoInterface.setData(documentString)
        size = allViewsToBeModified.size()
        for index in range(0, size):
            transformInfo = allViewsToBeModified.get(index)
            viewNameOfViewToBeModified = transformInfo.getName()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(transformInfoInterface.getName())
                stringBuffer.append(" is modifying view: ")
                stringBuffer.append(viewNameOfViewToBeModified)
                self.logUtil.putF(unicode(stringBuffer), self, "insert()")
            httpTransformInfoInterface = transformInfoInterface
            specifiedTransformInfoInterface = transformInfoEntityInterface.get(viewNameOfViewToBeModified, httpTransformInfoInterface.getPropertiesHashMap(), httpTransformInfoInterface.getPageContext())
            if specifiedTransformInfoInterface is None:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    stringBuffer.delete(0, stringBuffer.length())
                    stringBuffer.append(transformInfoInterface.getName())
                    stringBuffer.append(" is unable to add data to view: ")
                    stringBuffer.append(viewNameOfViewToBeModified)
                    stringBuffer.append(" since it does not exist")
                    self.logUtil.putF(unicode(stringBuffer), self, "insert()")
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF((_js if [_js for _js in (transformInfoInterface.getName(),)][0] is not None else "null") + " is adding data to view: " + (viewNameOfViewToBeModified if viewNameOfViewToBeModified is not None else "null"), self, "insert()")
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    stringBuffer.delete(0, stringBuffer.length())
                    stringBuffer.append(viewNameOfViewToBeModified)
                    stringBuffer.append(" is changing data in ")
                    stringBuffer.append(unicode(specifiedTransformInfoInterface.getDataFilePath()))
                    stringBuffer.append(" to the following data:\n")
                    stringBuffer.append(documentString)
                    self.logUtil.putF(unicode(stringBuffer), self, "insert()")
                self.write(specifiedTransformInfoInterface, documentString)
    

    # throws Exception
    @java_hints(specifiedTransformInfoInterface="TransformInfoInterface", documentString="str")
    def write(self, specifiedTransformInfoInterface, documentString):
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntity import TransformInfoEntity
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder import TransformInfoEntityBuilder
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("View Name: " + (_js if [_js for _js in (specifiedTransformInfoInterface.getName(),)][0] is not None else "null"), self, "write()")
        transformInfoEntityInterface = TransformInfoEntityBuilder.getInstance()
        specifiedTransformInfoInterface.setData(documentString)
        transformInfoEntityInterface.update(specifiedTransformInfoInterface.toHashMap())
    

    # throws Exception
    @java_hints(transformInfoInterface="TransformInfoInterface")
    def getViewDataForComponentsInObjectConfig(self, transformInfoInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntity import TransformInfoEntity
        from ab.org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder import TransformInfoEntityBuilder
        from ab.org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("View Name: " + (_js if [_js for _js in (transformInfoInterface.getName(),)][0] is not None else "null"), self, "getViewDataForComponentsInObjectConfig()")
        transformInfoObjectConfigInterface = transformInfoInterface.getObjectConfigInterface()
        allViewsToBeModified = transformInfoObjectConfigInterface.getGroupTransforms()
        transformInfoEntityInterface = TransformInfoEntityBuilder.getInstance()
        size = allViewsToBeModified.size()
        for index in range(0, size):
            nextTransformInfoInterface = allViewsToBeModified.get(index)
            viewNameOfViewToBeModified = nextTransformInfoInterface.getName()
            httpTransformInfoInterface = transformInfoInterface
            specifiedTransformInfoInterface = transformInfoEntityInterface.get(viewNameOfViewToBeModified, httpTransformInfoInterface.getPropertiesHashMap(), httpTransformInfoInterface.getPageContext())
            return specifiedTransformInfoInterface.getDataDocument()
        raise Exception("No Components Specified in ObjectConfig")
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.data.tables.transform.info.TransformInfoEntity import TransformInfoEntity
# from org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder import TransformInfoEntityBuilder
# from org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
# from org.w3c.dom.Document import Document
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _CustomizerUtil_instance():
    return CustomizerUtil()

lazy_static(CustomizerUtil, "instance", _CustomizerUtil_instance)

