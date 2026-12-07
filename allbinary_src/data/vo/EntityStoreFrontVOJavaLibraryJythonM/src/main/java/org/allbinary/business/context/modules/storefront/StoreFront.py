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
# package org.allbinary.business.context.modules.storefront

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.util.Date import Date
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface


class StoreFront(StoreFrontInterface):
    RESOURCES = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        from ab.org.allbinary.logic.io.path.AbPathUtil import AbPathUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.directory = Directory.getInstance()
        self.stringUtil = StringUtil.getInstance()
        self.abPathUtil = AbPathUtil.getInstance()
        self.name = self.stringUtil.EMPTY_STRING
        self.basketName = self.stringUtil.EMPTY_STRING
        self.homeHostName = self.stringUtil.EMPTY_STRING
        self.homeHostNamePath = self.abPathUtil.NO_ABPATH
        self.hostName = self.stringUtil.EMPTY_STRING
        self.hostNamePath = self.abPathUtil.NO_ABPATH
        self.testHomeHostName = self.stringUtil.EMPTY_STRING
        self.testHomeHostNamePath = self.abPathUtil.NO_ABPATH
        self.testHostName = self.stringUtil.EMPTY_STRING
        self.testHostNamePath = self.abPathUtil.NO_ABPATH
        self.imagePath = self.abPathUtil.NO_ABPATH
        self.staticPath = self.abPathUtil.NO_ABPATH
        self.categoryPath = self.abPathUtil.NO_ABPATH
        self.inventoryControl = self.stringUtil.EMPTY_STRING
        if "contextConfigurationInterface" not in vars(self): self.contextConfigurationInterface = None
        self.subStores = self.stringUtil.EMPTY_STRING
        self.tagLocation = self.stringUtil.EMPTY_STRING
        self.packageLocation = self.stringUtil.EMPTY_STRING
        self.ftp = self.stringUtil.EMPTY_STRING
        self.ftpPath = self.abPathUtil.NO_ABPATH
        self.ftpUserName = self.stringUtil.EMPTY_STRING
        self.ftpPassword = self.stringUtil.EMPTY_STRING
        self.testFtp = self.stringUtil.EMPTY_STRING
        self.testFtpPath = self.abPathUtil.NO_ABPATH
        self.testFtpUserName = self.stringUtil.EMPTY_STRING
        self.testFtpPassword = self.stringUtil.EMPTY_STRING
        self.timeCreated = self.stringUtil.EMPTY_STRING
        self.lastModified = self.stringUtil.EMPTY_STRING
        self.MINCHAR = 0
        self.MINSTORENAMELENGTH = 1
        self.MAXCHAR = 255
        self.EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        self.ONE_EMPTY_STRING_ARRAY = StringUtil.getInstance().ONE_EMPTY_STRING_ARRAY

    def __init__(self, *args):
        if len(args) == 0:
            StoreFront._constructor0(self, *args)
        elif len(args) == 1:
            StoreFront.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "HttpServletRequest" for base in type(args[0]).__mro__)):
            StoreFront._constructor1_1(self, *args)
        else:
            StoreFront._constructor1_2(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.business.context.configuration.ContextConfiguration import ContextConfiguration
        StoreFront._init_fields(self)
        self.contextConfigurationInterface = ContextConfiguration()
    

    def _constructor1_1(self, request):
        from ab.org.allbinary.business.context.configuration.ContextConfigurationInterfaceFactory import ContextConfigurationInterfaceFactory
        from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        StoreFront._init_fields(self)
        self.getFormData(RequestParams(request).toHashMap())
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
            self.logUtil.putF("TWB- needs update for adding and updating context configuration - currently defaults to admin context config", self, "StoreFront")
        self.setContextConfigurationInterface(ContextConfigurationInterfaceFactory.getInstance().getInstance("Admin"))
    

    def _constructor1_2(self, hashMap):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.configuration.ContextConfigurationInterfaceFactory import ContextConfigurationInterfaceFactory
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.w3c.dom.Document import Document
        StoreFront._init_fields(self)
        self.getFormData(hashMap)
        domDocumentString = hashMap.get(StoreFrontData.getInstance().CONFIGURATION)
        if domDocumentString is None:
            document = DomDocumentHelper.create(domDocumentString)
            self.setContextConfigurationInterface(ContextConfigurationInterfaceFactory.getInstance().getInstance(document))
    

    def isColumn(self, columnName):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.user.UserData import UserData
        if ((columnName > StoreFrontData.getInstance().NAME) - (columnName < StoreFrontData.getInstance().NAME)) == 0 or ((columnName > UserData.MAINEMAIL) - (columnName < UserData.MAINEMAIL)) == 0:
            return True
        else:
            return False
    

    # throws Exception
    def createPath_j2(self, key, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return AbPath(self.create(self.EMPTY_STRING, key, hashMap), StringUtil.getInstance().EMPTY_STRING)
    

    # throws Exception
    def createPath_j3(self, append, key, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return AbPath(self.create(append, key, hashMap), StringUtil.getInstance().EMPTY_STRING)

    def createPath(self, *args):
        implementation = StoreFront.__dict__.get("createPath_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, StoreFront)(*args)
        return super(StoreFront, self).createPath(*args)
    

    def get(self, key, hashMap):
        from ab.java.util.HashMap import HashMap
        return self.create(self.EMPTY_STRING, key, hashMap)
    

    def create(self, append, key, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        path = hashMap.get(key)
        if StringValidationUtil.getInstance().isEmpty(path):
            return self.EMPTY_STRING
        else:
            if self.isColumn(path):
                return unicode(hashMap.get(path)) + append
            else:
                return path
    

    # throws Exception
    def getFormData(self, storeHashMap):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        storeFrontData = StoreFrontData.getInstance()
        self.name = storeHashMap.get(storeFrontData.NAME)
        self.basketName = storeHashMap.get(storeFrontData.NAME)
        self.homeHostName = storeHashMap.get(storeFrontData.HOMEHOSTNAME)
        self.homeHostNamePath = self.createPath(storeFrontData.HOMEHOSTNAMEPATH, storeHashMap)
        self.hostName = storeHashMap.get(storeFrontData.HOSTNAME)
        self.hostNamePath = self.createPath(storeFrontData.HOSTNAMEPATH, storeHashMap)
        self.testHomeHostName = storeHashMap.get(storeFrontData.TESTHOMEHOSTNAME)
        self.testHomeHostNamePath = self.createPath(storeFrontData.TESTHOMEHOSTNAMEPATH, storeHashMap)
        self.testHostName = storeHashMap.get(storeFrontData.TESTHOSTNAME)
        self.testHostNamePath = self.createPath(storeFrontData.TESTHOSTNAMEPATH, storeHashMap)
        self.imagePath = self.createPath(StoreFront.RESOURCES, storeFrontData.IMAGEPATH, storeHashMap)
        self.staticPath = self.createPath(" Products" + unicode(AbPathData.getInstance().SEPARATOR), storeFrontData.STATICPATH, storeHashMap)
        self.categoryPath = self.createPath(StoreFront.RESOURCES, storeFrontData.CATEGORYPATH, storeHashMap)
        self.inventoryControl = storeHashMap.get(storeFrontData.INVENTORYCONTROL)
        self.subStores = storeHashMap.get(storeFrontData.SUBSTORES)
        self.tagLocation = storeHashMap.get(storeFrontData.TAGLOCATION)
        self.packageLocation = storeHashMap.get(storeFrontData.PACKAGELOCATION)
        self.ftp = storeHashMap.get(storeFrontData.FTP)
        self.ftpPath = self.createPath(storeFrontData.FTPPATH, storeHashMap)
        self.ftpUserName = storeHashMap.get(storeFrontData.FTPUSERNAME)
        self.ftpPassword = storeHashMap.get(storeFrontData.FTPPASSWORD)
        self.testFtp = storeHashMap.get(storeFrontData.TESTFTP)
        self.testFtpPath = self.createPath(storeFrontData.TESTFTPPATH, storeHashMap)
        self.testFtpUserName = storeHashMap.get(storeFrontData.TESTFTPUSERNAME)
        self.testFtpPassword = storeHashMap.get(storeFrontData.TESTFTPPASSWORD)
        self.timeCreated = storeHashMap.get(EntryData.getInstance().TIMECREATED)
        self.lastModified = storeHashMap.get(EntryData.getInstance().LASTMODIFIED)
    

    def isNameValid(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.string.SpecialCharacterUtil import SpecialCharacterUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.apache.commons.lang3.StringEscapeUtils import StringEscapeUtils
        if not (StringValidationUtil.getInstance().isValidRequired(self.name, self.MINSTORENAMELENGTH, self.MAXCHAR)):
            return False
        else:
            isEscapedCharactersContained = False
            storeNameEscaped = StringEscapeUtils.escapeHtml3(self.name)
            if ((self.name > storeNameEscaped) - (self.name < storeNameEscaped)) != 0:
                isEscapedCharactersContained = True
            stringValidationUtil = StringValidationUtil.getInstance()
            isSpacesContained = False
            if stringValidationUtil.containsSpaces(self.name):
                isSpacesContained = True
            if isSpacesContained or isEscapedCharactersContained:
                hashMap = SpecialCharacterUtil.getHashMap()
                hashMap.put([CommonSeps.getInstance().SPACE], self.ONE_EMPTY_STRING_ARRAY)
                self.name = Replace(hashMap).all(self.name)
        return True
    

    def isValid(self):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        valid = True
        valid = java_predicate(self, "isNameValid")
        stringValidationUtil = StringValidationUtil.getInstance()
        if not (stringValidationUtil.isValidRequired(self.basketName, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidRequired(self.homeHostName, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(unicode(self.homeHostNamePath), self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidRequired(self.hostName, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidRequired(unicode(self.hostNamePath), self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(self.testHomeHostName, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(unicode(self.testHomeHostNamePath), self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(self.testHostName, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(unicode(self.testHostNamePath), self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidRequired(unicode(self.imagePath), self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidRequired(unicode(self.staticPath), self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidRequired(unicode(self.categoryPath), self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidRequired(self.inventoryControl, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(self.subStores, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(self.tagLocation, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidRequired(self.packageLocation, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(self.ftp, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(unicode(self.ftpPath), self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(self.ftpUserName, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(self.ftpPassword, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(self.testFtp, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(unicode(self.testFtpPath), self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(self.testFtpUserName, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if not (stringValidationUtil.isValidNotRequired(self.testFtpPassword, self.MINCHAR, self.MAXCHAR)):
            valid = False
        if valid == True:
            return True
        else:
            return False
    

    def nameValidationInfo(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        stringValidationUtil = StringValidationUtil.getInstance()
        if not (stringValidationUtil.isValidRequired(self.name, self.MINCHAR, self.MAXCHAR)):
            stringBuffer = StringMaker()
            stringBuffer.append("Name is invalid. Must be < ")
            stringBuffer.appendint(self.MAXCHAR)
            stringBuffer.append(" and > 0 characters.<br>")
            return unicode(stringBuffer)
        return self.EMPTY_STRING
    

    def validationInfo(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringValidationUtil = StringValidationUtil.getInstance()
            stringBuffer = StringMaker()
            stringBuffer.append(self.nameValidationInfo())
            if not (stringValidationUtil.isValidRequired(self.basketName, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Basket name is invalid. Must be < ")
                stringBuffer.appendint(self.MAXCHAR)
                stringBuffer.append(" and > 0 characters.<br>")
            if not (stringValidationUtil.isValidRequired(self.homeHostName, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Home host name is invalid. Must be < ")
                stringBuffer.appendint(self.MAXCHAR)
                stringBuffer.append(" and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(unicode(self.homeHostNamePath), self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Home host name path is invalid. Must be < ")
                stringBuffer.appendint(self.MAXCHAR)
                stringBuffer.append(" and > 0 characters.<br>")
            if not (stringValidationUtil.isValidRequired(self.hostName, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Host name is invalid. Must be < ")
                stringBuffer.appendint(self.MAXCHAR)
                stringBuffer.append(" and > 0 characters.<br>")
            if not (stringValidationUtil.isValidRequired(unicode(self.hostNamePath), self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Host name path is invalid. Must be < ")
                stringBuffer.appendint(self.MAXCHAR)
                stringBuffer.append(" and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(self.testHomeHostName, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Test home host name is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(unicode(self.testHomeHostNamePath), self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Test home host name path is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(self.testHostName, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Test host name is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(unicode(self.testHostNamePath), self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Test host name path is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidRequired(unicode(self.imagePath), self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Image path is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidRequired(unicode(self.staticPath), self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Static path is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidRequired(unicode(self.categoryPath), self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Category path is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidRequired(self.inventoryControl, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Inventory control is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(self.subStores, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Sub stores is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(self.tagLocation, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Tag location is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidRequired(self.packageLocation, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Package location is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(self.ftp, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Ftp is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(unicode(self.ftpPath), self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Ftp path is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(self.ftpUserName, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Ftp username is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(self.ftpPassword, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Ftp password is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(self.testFtp, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Test ftp is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(unicode(self.testFtpPath), self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Test ftp Path is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(self.testFtpUserName, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Test ftp username is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            if not (stringValidationUtil.isValidNotRequired(self.testFtpPassword, self.MINCHAR, self.MAXCHAR)):
                stringBuffer.append("Test ftp password is invalid. Must be < " + unicode(self.MAXCHAR) + " and > 0 characters.<br>")
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "Error Validating Form"
    

    def getTestHtmlPath(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        return URLGLOBALS.getTestHtmlPath() + self.getCurrentHostNamePath()
    

    def getCurrentHostName(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        location = self.EMPTY_STRING
        if java_predicate(URLGLOBALS, "isTestingMode"):
            location = self.getTestHostName()
        else:
            location = self.getHostName()
        return location
    

    def getCurrentHostNamePath(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        location = self.EMPTY_STRING
        if java_predicate(URLGLOBALS, "isTestingMode"):
            location = self.getTestHostNamePath()
        else:
            location = self.getHostNamePath()
        return location
    

    def getCurrentHomeHostName(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        location = self.EMPTY_STRING
        if java_predicate(URLGLOBALS, "isTestingMode"):
            location = self.getTestHomeHostName()
        else:
            location = self.getHomeHostName()
        return location
    

    def getCurrentHomeHostNamePath(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        location = self.EMPTY_STRING
        if java_predicate(URLGLOBALS, "isTestingMode"):
            location = self.getTestHomeHostNamePath()
        else:
            location = self.getHomeHostNamePath()
        return location
    

    def getName(self):
        return self.name
    

    def getBasketName(self):
        return self.basketName
    

    def getHomeHostName(self):
        return self.homeHostName
    

    def getHomeHostNamePath(self):
        return unicode(self.homeHostNamePath)
    

    def getHostName(self):
        return self.hostName
    

    def getHostNamePath(self):
        return unicode(self.hostNamePath)
    

    def getTestHomeHostName(self):
        return self.testHomeHostName
    

    def getTestHomeHostNamePath(self):
        return unicode(self.testHomeHostNamePath)
    

    def getTestHostName(self):
        return self.testHostName
    

    def getTestHostNamePath(self):
        return unicode(self.testHostNamePath)
    

    def getStaticPath(self):
        return unicode(self.staticPath)
    

    def getCategoryPath(self):
        return unicode(self.categoryPath)
    

    def getInventoryControl(self):
        return self.inventoryControl
    

    # throws Exception
    def getSubStores(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        try:
            tokenizer = Tokenizer(CommonSeps.getInstance().SEMICOLON)
            subStoreVector = tokenizer.getTokensFromString(self.subStores, BasicArrayListD())
            return subStoreVector
        except Exception as e:
            raise e
    

    def getTagLocation(self):
        return self.tagLocation
    

    def getPackageLocation_j0(self):
        return self.packageLocation
    

    def getFtp(self):
        return self.ftp
    

    def getFtpUserName(self):
        return self.ftpUserName
    

    def getFtpPassword(self):
        return self.ftpPassword
    

    def getTestFtp(self):
        return self.testFtp
    

    def getTestFtpUserName(self):
        return self.testFtpUserName
    

    def getTestFtpPassword(self):
        return self.testFtpPassword
    

    def getFtpPath(self):
        return unicode(self.ftpPath)
    

    def getTestFtpPath(self):
        return unicode(self.testFtpPath)
    

    def getTimeCreated(self):
        return self.timeCreated
    

    def getLastModified(self):
        return self.lastModified
    

    def setName(self, value):
        self.name = value
    

    def setBasketName(self, value):
        self.basketName = value
    

    def setHomeHostName(self, value):
        self.homeHostName = value
    

    # throws Exception
    def setHomeHostNamePath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.homeHostNamePath = AbPath(value, StringUtil.getInstance().EMPTY_STRING)
    

    def setHostName(self, value):
        self.hostName = value
    

    # throws Exception
    def setHostNamePath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.hostNamePath = AbPath(value, StringUtil.getInstance().EMPTY_STRING)
    

    def setTestHomeHostName(self, value):
        self.testHomeHostName = value
    

    # throws Exception
    def setTestHomeHostNamePath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.testHomeHostNamePath = AbPath(value, StringUtil.getInstance().EMPTY_STRING)
    

    def setTestHostName(self, value):
        self.testHostName = value
    

    # throws Exception
    def setTestHostNamePath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.testHostNamePath = AbPath(value, StringUtil.getInstance().EMPTY_STRING)
    

    # throws Exception
    def setImagePath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.imagePath = AbPath(value, StringUtil.getInstance().EMPTY_STRING)
    

    # throws Exception
    def setStaticPath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.staticPath = AbPath(value, StringUtil.getInstance().EMPTY_STRING)
    

    # throws Exception
    def setCategoryPath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.categoryPath = AbPath(value, StringUtil.getInstance().EMPTY_STRING)
    

    def setSubStores(self, value):
        self.subStores = value
    

    def setTagLocation(self, value):
        self.tagLocation = value
    

    def setPackageLocation(self, value):
        self.packageLocation = value
    

    def setInventoryControl(self, value):
        self.inventoryControl = value
    

    def getPackageLocation_j1(self, value):
        self.packageLocation = value

    def getPackageLocation(self, *args):
        implementation = StoreFront.__dict__.get("getPackageLocation_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, StoreFront)(*args)
        return super(StoreFront, self).getPackageLocation(*args)
    

    def setFtp(self, value):
        self.ftp = value
    

    def setFtpUserName(self, value):
        self.ftpUserName = value
    

    def setFtpPassword(self, value):
        self.ftpPassword = value
    

    def setTestFtp(self, value):
        self.testFtp = value
    

    def setTestFtpUserName(self, value):
        self.testFtpUserName = value
    

    def setTestFtpPassword(self, value):
        self.testFtpPassword = value
    

    def setTimeCreated(self, value):
        self.timeCreated = value
    

    def setLastModified(self, value):
        self.lastModified = value
    

    # throws Exception
    def setFtpPath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.ftpPath = AbPath(value, StringUtil.getInstance().EMPTY_STRING)
    

    # throws Exception
    def setTestFtpPath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.testFtpPath = AbPath(value, StringUtil.getInstance().EMPTY_STRING)
    

    # throws Exception
    def createDirectories(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        storeAbPath = AbPath(URLGLOBALS.getWebappPath() + self.getCurrentHomeHostNamePath(), StringUtil.getInstance().EMPTY_STRING)
        if not (self.directory.create(storeAbPath)):
            return False
        if not (self.directory.create(AbPath(storeAbPath + self.getCategoryPath(), StringUtil.getInstance().EMPTY_STRING))):
            return False
        if not (self.directory.create(AbPath(storeAbPath + self.getStaticPath(), StringUtil.getInstance().EMPTY_STRING))):
            return False
        return True
    

    # throws Exception
    def install(self, current, total):
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if not (self.createDirectories()):
                raise Exception("Unable to create store directories")
            stringBuffer = StringMaker()
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append(URLGLOBALS.getMainPath())
            stringBuffer.append(FREEBLISKET_PATH_GLOBALS.getInstance().XSLPATH)
            viewPath = unicode(stringBuffer)
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append(viewPath)
            stringBuffer.append(FREEBLISKET_PATH_GLOBALS.getInstance().INSTALLPATH)
            fromDirectoryAbPath = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append(viewPath)
            stringBuffer.append("special")
            stringBuffer.append(AbPathData.getInstance().SEPARATOR)
            fromSpecialDirectoryAbPath = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append(viewPath)
            stringBuffer.append(self.getName())
            stringBuffer.append(AbPathData.getInstance().SEPARATOR)
            toDirectoryAbPath = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
            if current == 0:
                if not (self.directory.create(toDirectoryAbPath)):
                    raise Exception("Unable to create store view directory: " + unicode(toDirectoryAbPath))
            viewTotal = int((total * 85) / 100)
            installTotal = int((total * 93) / 100)
            if current < viewTotal:
                file = AbFile.createAbFileFromAbPath(fromSpecialDirectoryAbPath)
                if java_predicate(file, "isDirectory"):
                    halfViewTotal = int(viewTotal / 2)
                    if current < halfViewTotal:
                        self.installViews(fromSpecialDirectoryAbPath, toDirectoryAbPath, current, halfViewTotal)
                    elif current < viewTotal:
                        self.installViews(fromDirectoryAbPath, toDirectoryAbPath, current - halfViewTotal, viewTotal - halfViewTotal)
                else:
                    self.installViews(fromDirectoryAbPath, toDirectoryAbPath, current, viewTotal)
            elif current < installTotal:
                self.installResources(fromDirectoryAbPath, current - viewTotal, installTotal - viewTotal)
            else:
                self.installMedia(fromDirectoryAbPath, current - installTotal, total - installTotal)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "install()", e)
            raise e
    

    # throws Exception
    def installViews(self, fromDirectoryAbPath, toDirectoryAbPath, current, total):
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        FileUtil.getInstance().copyDirectoryPortion(fromDirectoryAbPath, toDirectoryAbPath, True, False, current, total)
    

    # throws Exception
    def installResources(self, fromDirectoryAbPath, current, total):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringBuffer.append(unicode(fromDirectoryAbPath))
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        stringBuffer.append("Resources")
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        installCategoryAbPath = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(URLGLOBALS.getMainPath())
        stringBuffer.append(self.getCurrentHomeHostNamePath())
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        stringBuffer.append(self.getCategoryPath())
        categoryAbPath = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
        FileUtil.getInstance().copyDirectoryPortion(installCategoryAbPath, categoryAbPath, True, False, current, total)
    

    # throws Exception
    def installMedia(self, fromDirectoryAbPath, current, total):
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringBuffer.append(unicode(fromDirectoryAbPath))
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        stringBuffer.append(FREEBLISKET_PATH_GLOBALS.getInstance().TEMPLATEPATH)
        stringBuffer.append("images")
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        viewStoreImagesDirectoryAbPath = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
        storeAbPath = AbPath(URLGLOBALS.getWebappPath() + self.getCurrentHomeHostNamePath(), StringUtil.getInstance().EMPTY_STRING)
        FileUtil.getInstance().copyDirectoryPortion(viewStoreImagesDirectoryAbPath, storeAbPath, True, False, current, total)
    

    # throws Exception
    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.context.configuration.ContextConfigurationDomDocumentMapping import ContextConfigurationDomDocumentMapping
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        dataVector = BasicArrayListD()
        dataVector.add(self.name)
        dataVector.add(self.homeHostName)
        dataVector.add(unicode(self.homeHostNamePath))
        dataVector.add(self.hostName)
        dataVector.add(unicode(self.hostNamePath))
        dataVector.add(self.testHomeHostName)
        dataVector.add(unicode(self.testHomeHostNamePath))
        dataVector.add(self.testHostName)
        dataVector.add(unicode(self.testHostNamePath))
        dataVector.add(unicode(self.imagePath))
        dataVector.add(unicode(self.staticPath))
        dataVector.add(unicode(self.categoryPath))
        dataVector.add(self.inventoryControl)
        contextConfigurationDomDocumentMapping = ContextConfigurationDomDocumentMapping(self.getContextConfigurationInterface())
        dataVector.add(contextConfigurationDomDocumentMapping.toDomDocumentString())
        dataVector.add(self.subStores)
        dataVector.add(self.tagLocation)
        dataVector.add(self.packageLocation)
        dataVector.add(self.ftp)
        dataVector.add(unicode(self.ftpPath))
        dataVector.add(self.ftpUserName)
        dataVector.add(self.ftpPassword)
        dataVector.add(self.testFtp)
        dataVector.add(unicode(self.testFtpPath))
        dataVector.add(self.testFtpUserName)
        dataVector.add(self.testFtpPassword)
        calendar = Calendar.getInstance()
        time = unicode(unicode(int(calendar.getTimeInMillis())))
        dataVector.add(time)
        dataVector.add(time)
        return dataVector
    

    # throws Exception
    def toHashMap(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.configuration.ContextConfigurationDomDocumentMapping import ContextConfigurationDomDocumentMapping
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        storeFrontData = StoreFrontData.getInstance()
        dataHashMap = StdUtil.getInstance().createHashMap()
        dataHashMap.put(storeFrontData.NAME, self.name)
        dataHashMap.put(storeFrontData.HOMEHOSTNAME, self.homeHostName)
        dataHashMap.put(storeFrontData.HOMEHOSTNAMEPATH, unicode(self.homeHostNamePath))
        dataHashMap.put(storeFrontData.HOSTNAME, self.hostName)
        dataHashMap.put(storeFrontData.HOSTNAMEPATH, unicode(self.hostNamePath))
        dataHashMap.put(storeFrontData.TESTHOMEHOSTNAME, self.testHomeHostName)
        dataHashMap.put(storeFrontData.TESTHOMEHOSTNAMEPATH, unicode(self.testHomeHostNamePath))
        dataHashMap.put(storeFrontData.TESTHOSTNAME, self.testHostName)
        dataHashMap.put(storeFrontData.TESTHOSTNAMEPATH, unicode(self.testHostNamePath))
        dataHashMap.put(storeFrontData.IMAGEPATH, unicode(self.imagePath))
        dataHashMap.put(storeFrontData.STATICPATH, unicode(self.staticPath))
        dataHashMap.put(storeFrontData.CATEGORYPATH, unicode(self.categoryPath))
        dataHashMap.put(storeFrontData.INVENTORYCONTROL, self.inventoryControl)
        contextConfigurationDomDocumentMapping = ContextConfigurationDomDocumentMapping(self.getContextConfigurationInterface())
        dataHashMap.put(storeFrontData.CONFIGURATION, contextConfigurationDomDocumentMapping.toDomDocumentString())
        dataHashMap.put(storeFrontData.SUBSTORES, self.subStores)
        dataHashMap.put(storeFrontData.TAGLOCATION, self.tagLocation)
        dataHashMap.put(storeFrontData.PACKAGELOCATION, self.packageLocation)
        dataHashMap.put(storeFrontData.FTP, self.ftp)
        dataHashMap.put(storeFrontData.FTPPATH, unicode(self.ftpPath))
        dataHashMap.put(storeFrontData.FTPUSERNAME, self.ftpUserName)
        dataHashMap.put(storeFrontData.FTPPASSWORD, self.ftpPassword)
        dataHashMap.put(storeFrontData.TESTFTP, self.testFtp)
        dataHashMap.put(storeFrontData.TESTFTPPATH, unicode(self.testFtpPath))
        dataHashMap.put(storeFrontData.TESTFTPUSERNAME, self.testFtpUserName)
        dataHashMap.put(storeFrontData.TESTFTPPASSWORD, self.testFtpPassword)
        calendar = Calendar.getInstance()
        time = unicode(unicode(int(calendar.getTimeInMillis())))
        dataHashMap.put(EntryData.getInstance().LASTMODIFIED, time)
        return dataHashMap
    

    def getKey(self):
        return self.getName()
    

    def getContextConfigurationInterface(self):
        from ab.org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface
        return self.contextConfigurationInterface
    

    def setContextConfigurationInterface(self, contextConfigurationInterface):
        from ab.org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface
        self.contextConfigurationInterface = contextConfigurationInterface
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.context.configuration.ContextConfiguration import ContextConfiguration
# from org.allbinary.business.context.configuration.ContextConfigurationDomDocumentMapping import ContextConfigurationDomDocumentMapping
# from org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface
# from org.allbinary.business.context.configuration.ContextConfigurationInterfaceFactory import ContextConfigurationInterfaceFactory
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.request.RequestParams import RequestParams
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileUtil import FileUtil
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.io.path.AbPathUtil import AbPathUtil
# from org.allbinary.logic.string.SpecialCharacterUtil import SpecialCharacterUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.apache.commons.lang3.StringEscapeUtils import StringEscapeUtils
# from org.w3c.dom.Document import Document
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _StoreFront_RESOURCES():
    from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
    return " Resources" + unicode(AbPathData.getInstance().SEPARATOR)

lazy_static(StoreFront, "RESOURCES", _StoreFront_RESOURCES)

