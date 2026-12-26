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
# package org.allbinary.logic.visual.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import datetime
from ab.java.util.Calendar import Calendar
from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface


class TransformInfo(TransformInfoInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.abeClientInformation = ServiceClientInformationInterfaceFactory.getInstance()
        self.isChild_field = False
        if "name" not in vars(self): self.name = None
        if "storeName" not in vars(self): self.storeName = None
        if "objectFileName" not in vars(self): self.objectFileName = None
        if "anyType" not in vars(self): self.anyType = None
        if "objectConfigFileName" not in vars(self): self.objectConfigFileName = None
        if "objectConfigInterface" not in vars(self): self.objectConfigInterface = None
        if "template" not in vars(self): self.template = None
        if "templateFileName" not in vars(self): self.templateFileName = None
        if "dataFileName" not in vars(self): self.dataFileName = None
        self.data = StringUtil.getInstance().EMPTY_STRING

    def __init__(self, *args):
        if len(args) == 0:
            TransformInfo._constructor0(self, *args)
        elif len(args) == 1:
            TransformInfo._constructor1(self, *args)
        elif len(args) == 5:
            TransformInfo._constructor5(self, *args)
    

    def _constructor0(self):
        TransformInfo._init_fields(self)
    

    @java_hints(name="str")
    def _constructor1(self, name):
        TransformInfo._init_fields(self)
        self.setName(name)
    

    @java_hints(name="str", objectFileName="str", objectConfigFileName="str", templateFileName="str", dataFileName="str")
    def _constructor5(self, name, objectFileName, objectConfigFileName, templateFileName, dataFileName):
        TransformInfo._init_fields(self)
        self.setName(name)
        self.setObjectFile(objectFileName)
        self.setObjectConfigFile(objectConfigFileName)
        self.setTemplateFile(templateFileName)
        self.setDataFile(dataFileName)
    

    # throws Exception
    @java_hints(hashMap="HashMap")
    def override(self, hashMap):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
        from ab.org.allbinary.logic.io.OutputTypeData import OutputTypeData
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.transform.info.data.TransformInfoDataData import TransformInfoDataData
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfig import TransformInfoObjectConfig
        from ab.org.allbinary.logic.visual.transform.info.template.TransformInfoTemplateData import TransformInfoTemplateData
        from ab.org.allbinary.logic.visual.transform.info.viewObject.TransformInfoObjectData import TransformInfoObjectData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        transformInfoData = TransformInfoData.getInstance()
        stringValidationUtil = StringValidationUtil.getInstance()
        aName = hashMap.get(transformInfoData.NAME)
        if not (stringValidationUtil.isEmpty(aName)):
            self.name = aName
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer = StringMaker()
            stringBuffer.append("TransformInfo properties overridden for: ")
            stringBuffer.append(self.getName())
            stringBuffer.append("\n properties: ")
            stringBuffer.append(unicode(hashMap))
            self.logUtil.putF(unicode(stringBuffer), self, "override(HashMap hashMap)")
        aStoreName = hashMap.get(StoreFrontData.getInstance().NAME)
        if not (stringValidationUtil.isEmpty(aStoreName)):
            self.storeName = aStoreName
        aObjectFileName = hashMap.get(transformInfoData.OBJECTFILENAME)
        if not (stringValidationUtil.isEmpty(aObjectFileName)):
            self.objectFileName = aObjectFileName
        stringBuffer = StringMaker()
        stringBuffer.append(URLGLOBALS.getMainPath())
        stringBuffer.append(FREEBLISKET_PATH_GLOBALS.getInstance().XSLPATH)
        stringBuffer.append(self.storeName)
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        fileAbPath = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
        aObject = hashMap.get(transformInfoData.OBJECT)
        if not (stringValidationUtil.isEmpty(aObject)):
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("TransformInfo override view Object for: " + (_js if [_js for _js in (self.getName(),)][0] is not None else "null"), self, "override(HashMap hashMap)")
            fileDataString = CryptFileReader(TransformInfoObjectData.getInstance().UNCRYPTED_EXTENSION, TransformInfoObjectData.getInstance().ENCRYPTED_EXTENSION).get(AbPath(unicode(fileAbPath), aObject))
            if fileDataString is not None:
                self.anyType = fileDataString
        if not (stringValidationUtil.isEmpty(hashMap.get(transformInfoData.OBJECTCONFIG))):
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("TransformInfo override ObjectConfig for: " + (_js if [_js for _js in (self.getName(),)][0] is not None else "null"), self, "override(HashMap hashMap)")
            self.setObjectConfig(hashMap.get(transformInfoData.OBJECTCONFIG))
        objectConfigFileName = hashMap.get(transformInfoData.OBJECTCONFIGFILENAME)
        if not (stringValidationUtil.isEmpty(objectConfigFileName)):
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("TransformInfo override ObjectConfig File for: " + (_js if [_js for _js in (self.getName(),)][0] is not None else "null"), self, "override(HashMap hashMap)")
            self.setObjectConfigFile(objectConfigFileName)
        type_ = hashMap.get(OutputTypeData.getInstance().NAME)
        if not (stringValidationUtil.isEmpty(type_)):
            if self.getObjectConfigInterface() is None:
                self.setObjectConfigInterface(TransformInfoObjectConfig(self))
            self.getObjectConfigInterface().setOutputTypeName(type_)
        aTemplateFileName = hashMap.get(transformInfoData.TEMPLATEFILENAME)
        if not (stringValidationUtil.isEmpty(aTemplateFileName)):
            self.templateFileName = aTemplateFileName
        aTemplate = hashMap.get(transformInfoData.TEMPLATE)
        if not (stringValidationUtil.isEmpty(aTemplate)):
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("TransformInfo override Template for: " + (_js if [_js for _js in (self.getName(),)][0] is not None else "null"), self, "override(HashMap hashMap)")
            fileDataString = CryptFileReader(TransformInfoTemplateData.getInstance().UNCRYPTED_EXTENSION, TransformInfoTemplateData.getInstance().ENCRYPTED_EXTENSION).get(AbPath(unicode(fileAbPath), aTemplate))
            if not (stringValidationUtil.isEmpty(fileDataString)):
                self.template = fileDataString
        aDataFileName = hashMap.get(transformInfoData.DATAFILENAME)
        if not (stringValidationUtil.isEmpty(aDataFileName)):
            self.dataFileName = aDataFileName
        aData = hashMap.get(transformInfoData.DATA)
        if not (stringValidationUtil.isEmpty(aData)):
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("TransformInfo override Data for: " + (_js if [_js for _js in (self.getName(),)][0] is not None else "null"), self, "override(HashMap hashMap)")
            fileDataString = CryptFileReader(TransformInfoDataData.getInstance().UNCRYPTED_EXTENSION, TransformInfoDataData.getInstance().ENCRYPTED_EXTENSION).get(AbPath(unicode(fileAbPath), aData))
            if not (stringValidationUtil.isEmpty(fileDataString)):
                self.data = fileDataString
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer = StringMaker()
            stringBuffer.append("Name: ")
            stringBuffer.append(aName)
            stringBuffer.append("\nTemp Object File: ")
            stringBuffer.append(aObject)
            stringBuffer.append("\nTemp Object Config File: ")
            stringBuffer.append(unicode(self.getObjectConfigFilePath()))
            stringBuffer.append("\nTemp Template File: ")
            stringBuffer.append(aTemplate)
            stringBuffer.append("\nTemp Data File: ")
            stringBuffer.append(aData)
            stringBuffer.append("\nStore Name: ")
            stringBuffer.append(aStoreName)
            stringBuffer.append("\nObjectFile: ")
            stringBuffer.append(self.getObjectFile())
            stringBuffer.append("->TransformInfo")
            self.logUtil.putF(unicode(stringBuffer), self, "TransformInfoInterface(HashMap)")
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERFACTORY):
            self.logUtil.putF(self.log(), self, "override")
    

    def log(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append("Name: ")
        stringBuffer.append(self.name)
        stringBuffer.append("\nObject File: ")
        stringBuffer.append(self.objectFileName)
        stringBuffer.append("\nObject Config File Path: ")
        stringBuffer.append(self.getObjectConfigFile())
        stringBuffer.append("\nTemplate File: ")
        stringBuffer.append(self.templateFileName)
        stringBuffer.append("\nData File: ")
        stringBuffer.append(self.dataFileName)
        stringBuffer.append("\nStore Name: ")
        stringBuffer.append(self.storeName)
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        stringBuffer.append(self.getObjectFile())
        stringBuffer.append("->TransformInfo")
        stringBuffer.append("TransformInfoInterface(HashMap)")
        return unicode(stringBuffer)
    

    @java_hints(value="str")
    def setName(self, value):
        self.name = value
    

    @java_hints(value="str")
    def setStoreName(self, value):
        self.storeName = value
    

    def getStoreName(self):
        return self.storeName
    

    @java_hints(anyType="object")
    def setObject(self, anyType):
        self.anyType = anyType
    

    @java_hints(value="str")
    def setObjectFile(self, value):
        self.objectFileName = value
    

    @java_hints(value="str")
    def setTemplate(self, value):
        self.template = value
    

    @java_hints(value="str")
    def setTemplateFile(self, value):
        self.templateFileName = value
    

    # throws Exception
    @java_hints(value="str")
    def setObjectConfigFileName(self, value):
        self.objectConfigFileName = value
    

    # throws Exception
    @java_hints(value="str")
    def setObjectConfigFile(self, value):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigAndManipulatorFactory import TransformInfoObjectConfigAndManipulatorFactory
        self.objectConfigFileName = value
        self.setObjectConfigInterface(TransformInfoObjectConfigAndManipulatorFactory.getInstance().getInstance(self.abeClientInformation, self, self.getObjectConfigFilePath()))
    

    # throws Exception
    @java_hints(value="str")
    def setObjectConfig(self, value):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigAndManipulatorFactory import TransformInfoObjectConfigAndManipulatorFactory
        from ab.org.w3c.dom.Document import Document
        document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(value)
        self.setObjectConfigInterface(TransformInfoObjectConfigAndManipulatorFactory.getInstance().getInstance(self.abeClientInformation, self, document))
    

    @java_hints(value="str")
    def setDataFile(self, value):
        self.dataFileName = value
    

    @java_hints(value="str")
    def setData(self, value):
        self.data = value
    

    def getName(self):
        return self.name
    

    def getObject(self):
        return self.anyType
    

    def getObjectFile(self):
        return self.objectFileName
    

    def getTemplate(self):
        return self.template
    

    def getTemplateFile(self):
        return self.templateFileName
    

    # throws Exception
    def getTemplateFilePath(self):
        from ab.org.allbinary.logic.io.path.AbFilePath import AbFilePath
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbFilePath(self.getTemplateFile())
    

    # throws Exception
    def getObjectConfigFilePath(self):
        from ab.org.allbinary.logic.io.path.AbFilePath import AbFilePath
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbFilePath(self.getObjectConfigFile())
    

    # throws Exception
    def getDataFilePath(self):
        from ab.org.allbinary.logic.io.path.AbFilePath import AbFilePath
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbFilePath(self.getDataFile())
    

    def getObjectConfigFile(self):
        return self.objectConfigFileName
    

    def getData(self):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.transform.info.data.TransformInfoDataData import TransformInfoDataData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringValidationUtil = StringValidationUtil.getInstance()
        dataFileString = self.getDataFile()
        if not (stringValidationUtil.isEmpty(dataFileString)):
            try:
                fileData = CryptFileReader(TransformInfoDataData.getInstance().UNCRYPTED_EXTENSION, TransformInfoDataData.getInstance().ENCRYPTED_EXTENSION).get(self.getDataFilePath())
                if not (stringValidationUtil.isEmpty(self.data)):
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                        self.logUtil.putF("Data File overriding existing data: " + java_str(self.getDataFilePath()), self, "getData()")
                self.data = fileData
            except Exception as e:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                    self.logUtil.put("Could Not Load Data from: " + (_js if [_js for _js in (self.getDataFile(),)][0] is not None else "null"), self, "getData()", e)
        try:
            if not (stringValidationUtil.isEmpty(self.data)):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                    self.logUtil.putF("Data: " + (_js if [_js for _js in (XmlDocumentHelper.toString(getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(self.data)),)][0] is not None else "null"), self, "getData()")
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                    stringBuffer = StringMaker()
                    stringBuffer.append("Name: ")
                    stringBuffer.append(self.name)
                    stringBuffer.append("\nEmpty Data For: ")
                    stringBuffer.append(dataFileString)
                    stringBuffer.append("\nPath: ")
                    stringBuffer.append(self.getDataFilePath().toFileSystemString())
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                        self.logUtil.putF(unicode(stringBuffer), self, "getData()")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Could Not Preview Data: " + (self.data if self.data is not None else "null"), self, "getData()", e)
        return self.data
    

    # throws Exception
    def getDataDocument(self):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        localData = self.getData()
        stringValidationUtil = StringValidationUtil.getInstance()
        if stringValidationUtil.isEmpty(localData):
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.putF("No Data So Creating New Document", self, "getDataDocument()")
            return DomDocumentHelper.create()
        else:
            document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(localData)
            return document
    

    def getDataFile(self):
        return self.dataFileName
    

    def toHashMap(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.control.crypt.Encoder import Encoder
        transformInfoData = TransformInfoData.getInstance()
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(transformInfoData.NAME, self.name)
        hashMap.put(StoreFrontData.getInstance().NAME, self.storeName)
        hashMap.put(transformInfoData.OBJECTFILENAME, self.objectFileName)
        hashMap.put(transformInfoData.OBJECT, self.anyType)
        hashMap.put(transformInfoData.OBJECTCONFIGFILENAME, self.getObjectConfigFile())
        hashMap.put(transformInfoData.OBJECTCONFIG, Encoder.encode(java_get_bytes(unicode(self.getObjectConfigInterface()))))
        hashMap.put(transformInfoData.TEMPLATEFILENAME, self.templateFileName)
        hashMap.put(transformInfoData.TEMPLATE, self.template)
        hashMap.put(transformInfoData.DATAFILENAME, self.dataFileName)
        hashMap.put(transformInfoData.DATA, Encoder.encode(java_get_bytes(self.data)))
        calendar = Calendar.getInstance()
        time = java_new_string(unicode(int(calendar.getTimeInMillis())))
        hashMap.put(EntryData.getInstance().LASTMODIFIED, time)
        return hashMap
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.control.crypt.Encoder import Encoder
        vector = BasicArrayListD()
        vector.add(self.name)
        vector.add(self.storeName)
        vector.add(self.objectFileName)
        vector.add(self.anyType)
        vector.add(self.getObjectConfigFile())
        vector.add(Encoder.encode(java_get_bytes(unicode(self.getObjectConfigInterface()))))
        vector.add(self.templateFileName)
        vector.add(self.template)
        vector.add(self.dataFileName)
        vector.add(Encoder.encode(java_get_bytes(self.data)))
        calendar = Calendar.getInstance()
        time = java_new_string(unicode(int(calendar.getTimeInMillis())))
        vector.add(time)
        vector.add(time)
        return vector
    

    def getKey(self):
        return self.getName()
    

    def setChild(self):
        self.isChild_field = True
    

    def isChild(self):
        return self.isChild_field
    

    def getObjectConfigInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        return self.objectConfigInterface
    

    @java_hints(objectConfigInterface="TransformInfoObjectConfigInterface")
    def setObjectConfigInterface(self, objectConfigInterface):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        self.objectConfigInterface = objectConfigInterface
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.Encoder import Encoder
# from org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
# from org.allbinary.logic.io.OutputTypeData import OutputTypeData
# from org.allbinary.logic.io.path.AbFilePath import AbFilePath
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
# from org.allbinary.logic.visual.transform.info.data.TransformInfoDataData import TransformInfoDataData
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfig import TransformInfoObjectConfig
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigAndManipulatorFactory import TransformInfoObjectConfigAndManipulatorFactory
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
# from org.allbinary.logic.visual.transform.info.template.TransformInfoTemplateData import TransformInfoTemplateData
# from org.allbinary.logic.visual.transform.info.viewObject.TransformInfoObjectData import TransformInfoObjectData
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


