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

import datetime
from ab.java.util.Calendar import Calendar
from ab.java.util.Date import Date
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
    

    def _constructor1(self, name):
        TransformInfo._init_fields(self)
        self.setName(name)
    

    def _constructor5(self, name, objectFileName, objectConfigFileName, templateFileName, dataFileName):
        TransformInfo._init_fields(self)
        self.setName(name)
        self.setObjectFile(objectFileName)
        self.setObjectConfigFile(objectConfigFileName)
        self.setTemplateFile(templateFileName)
        self.setDataFile(dataFileName)
    

    # throws Exception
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
                self.logUtil.putF("TransformInfo override view Object for: " + self.getName(), self, "override(HashMap hashMap)")
            fileDataString = CryptFileReader(TransformInfoObjectData.getInstance().UNCRYPTED_EXTENSION, TransformInfoObjectData.getInstance().ENCRYPTED_EXTENSION).get(AbPath(unicode(fileAbPath), aObject))
            if fileDataString is not None:
                self.anyType = fileDataString
        if not (stringValidationUtil.isEmpty(hashMap.get(transformInfoData.OBJECTCONFIG))):
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("TransformInfo override ObjectConfig for: " + self.getName(), self, "override(HashMap hashMap)")
            self.setObjectConfig(hashMap.get(transformInfoData.OBJECTCONFIG))
        objectConfigFileName = hashMap.get(transformInfoData.OBJECTCONFIGFILENAME)
        if not (stringValidationUtil.isEmpty(objectConfigFileName)):
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("TransformInfo override ObjectConfig File for: " + self.getName(), self, "override(HashMap hashMap)")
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
                self.logUtil.putF("TransformInfo override Template for: " + self.getName(), self, "override(HashMap hashMap)")
            fileDataString = CryptFileReader(TransformInfoTemplateData.getInstance().UNCRYPTED_EXTENSION, TransformInfoTemplateData.getInstance().ENCRYPTED_EXTENSION).get(AbPath(unicode(fileAbPath), aTemplate))
            if not (stringValidationUtil.isEmpty(fileDataString)):
                self.template = fileDataString
        aDataFileName = hashMap.get(transformInfoData.DATAFILENAME)
        if not (stringValidationUtil.isEmpty(aDataFileName)):
            self.dataFileName = aDataFileName
        aData = hashMap.get(transformInfoData.DATA)
        if not (stringValidationUtil.isEmpty(aData)):
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("TransformInfo override Data for: " + self.getName(), self, "override(HashMap hashMap)")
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
    

    def setName(self, value):
        self.name = value
    

    def setStoreName(self, value):
        self.storeName = value
    

    def getStoreName(self):
        return self.storeName
    

    def setObject(self, anyType):
        self.anyType = anyType
    

    def setObjectFile(self, value):
        self.objectFileName = value
    

    def setTemplate(self, value):
        self.template = value
    

    def setTemplateFile(self, value):
        self.templateFileName = value
    

    # throws Exception
    def setObjectConfigFileName(self, value):
        self.objectConfigFileName = value
    

    # throws Exception
    def setObjectConfigFile(self, value):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigAndManipulatorFactory import TransformInfoObjectConfigAndManipulatorFactory
        self.objectConfigFileName = value
        self.setObjectConfigInterface(TransformInfoObjectConfigAndManipulatorFactory.getInstance().getInstance(self.abeClientInformation, self, self.getObjectConfigFilePath()))
    

    # throws Exception
    def setObjectConfig(self, value):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigAndManipulatorFactory import TransformInfoObjectConfigAndManipulatorFactory
        from ab.org.w3c.dom.Document import Document
        document = DomDocumentHelper.create(value)
        self.setObjectConfigInterface(TransformInfoObjectConfigAndManipulatorFactory.getInstance().getInstance(self.abeClientInformation, self, document))
    

    def setDataFile(self, value):
        self.dataFileName = value
    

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
                        self.logUtil.putF("Data File overriding existing data: " + unicode(self.getDataFilePath()), self, "getData()")
                self.data = fileData
            except Exception as e:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                    self.logUtil.put("Could Not Load Data from: " + unicode(self.getDataFile()), self, "getData()", e)
        try:
            if not (stringValidationUtil.isEmpty(self.data)):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                    self.logUtil.putF("Data: " + XmlDocumentHelper.toString(DomDocumentHelper.create(self.data)), self, "getData()")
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
                self.logUtil.put("Could Not Preview Data: " + self.data, self, "getData()", e)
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
            document = DomDocumentHelper.create(localData)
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
        hashMap.put(transformInfoData.OBJECTCONFIG, Encoder.encode(list(unicode(self.getObjectConfigInterface()).encode())))
        hashMap.put(transformInfoData.TEMPLATEFILENAME, self.templateFileName)
        hashMap.put(transformInfoData.TEMPLATE, self.template)
        hashMap.put(transformInfoData.DATAFILENAME, self.dataFileName)
        hashMap.put(transformInfoData.DATA, Encoder.encode(list(self.data.encode())))
        calendar = Calendar.getInstance()
        time = unicode(unicode(int(calendar.getTimeInMillis())))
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
        vector.add(Encoder.encode(list(unicode(self.getObjectConfigInterface()).encode())))
        vector.add(self.templateFileName)
        vector.add(self.template)
        vector.add(self.dataFileName)
        vector.add(Encoder.encode(list(self.data.encode())))
        calendar = Calendar.getInstance()
        time = unicode(unicode(int(calendar.getTimeInMillis())))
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


