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
# package org.allbinary.business.context.modules.storefronts

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.context.modules.storefronts.BasicStoreFrontInterface import BasicStoreFrontInterface


class BasicStoreFront(BasicStoreFrontInterface):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "userName" not in vars(self): self.userName = None
        if "basketName" not in vars(self): self.basketName = None
        if "homeHostName" not in vars(self): self.homeHostName = None
        if "homeHostNamePath" not in vars(self): self.homeHostNamePath = None
        if "hostName" not in vars(self): self.hostName = None
        if "hostNamePath" not in vars(self): self.hostNamePath = None
        if "testHomeHostName" not in vars(self): self.testHomeHostName = None
        if "testHomeHostNamePath" not in vars(self): self.testHomeHostNamePath = None
        if "testHostName" not in vars(self): self.testHostName = None
        if "testHostNamePath" not in vars(self): self.testHostNamePath = None
        if "imagePath" not in vars(self): self.imagePath = None
        if "staticPath" not in vars(self): self.staticPath = None
        if "categoryPath" not in vars(self): self.categoryPath = None
        if "inventoryControl" not in vars(self): self.inventoryControl = None
        if "subStores" not in vars(self): self.subStores = None
        if "tagLocation" not in vars(self): self.tagLocation = None
        if "packageLocation" not in vars(self): self.packageLocation = None
        if "ftp" not in vars(self): self.ftp = None
        if "ftpPath" not in vars(self): self.ftpPath = None
        if "ftpUserName" not in vars(self): self.ftpUserName = None
        if "ftpPassword" not in vars(self): self.ftpPassword = None
        if "testFtp" not in vars(self): self.testFtp = None
        if "testFtpPath" not in vars(self): self.testFtpPath = None
        if "testFtpUserName" not in vars(self): self.testFtpUserName = None
        if "testFtpPassword" not in vars(self): self.testFtpPassword = None
        if "timeCreated" not in vars(self): self.timeCreated = None
        if "lastModified" not in vars(self): self.lastModified = None

    def __init__(self, *args):
        if len(args) == 0:
            BasicStoreFront._constructor0(self, *args)
        elif len(args) == 1:
            BasicStoreFront._constructor1(self, *args)
    

    def _constructor0(self):
        BasicStoreFront._init_fields(self)
    

    @java_hints(storeHashMap="HashMap")
    def _constructor1(self, storeHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        BasicStoreFront._init_fields(self)
        storeFrontData = StoreFrontData.getInstance()
        self.name = storeHashMap.get(storeFrontData.NAME)
        self.userName = storeHashMap.get(UserData.USERNAME)
        self.basketName = storeHashMap.get(storeFrontData.NAME)
        self.homeHostName = storeHashMap.get(storeFrontData.HOMEHOSTNAME)
        self.homeHostNamePath = storeHashMap.get(storeFrontData.HOMEHOSTNAMEPATH)
        self.hostName = storeHashMap.get(storeFrontData.HOSTNAME)
        self.hostNamePath = storeHashMap.get(storeFrontData.HOSTNAMEPATH)
        self.testHomeHostName = storeHashMap.get(storeFrontData.TESTHOMEHOSTNAME)
        self.testHomeHostNamePath = storeHashMap.get(storeFrontData.TESTHOMEHOSTNAMEPATH)
        self.testHostName = storeHashMap.get(storeFrontData.TESTHOSTNAME)
        self.testHostNamePath = storeHashMap.get(storeFrontData.TESTHOSTNAMEPATH)
        self.imagePath = storeHashMap.get(storeFrontData.IMAGEPATH)
        self.staticPath = storeHashMap.get(storeFrontData.STATICPATH)
        self.categoryPath = storeHashMap.get(storeFrontData.CATEGORYPATH)
        self.inventoryControl = storeHashMap.get(storeFrontData.INVENTORYCONTROL)
        self.subStores = storeHashMap.get(storeFrontData.SUBSTORES)
        self.tagLocation = storeHashMap.get(storeFrontData.TAGLOCATION)
        self.packageLocation = storeHashMap.get(storeFrontData.PACKAGELOCATION)
        self.ftp = storeHashMap.get(storeFrontData.FTP)
        self.ftpPath = storeHashMap.get(storeFrontData.FTPPATH)
        self.ftpUserName = storeHashMap.get(storeFrontData.FTPUSERNAME)
        self.ftpPassword = storeHashMap.get(storeFrontData.FTPPASSWORD)
        self.testFtp = storeHashMap.get(storeFrontData.TESTFTP)
        self.testFtpPath = storeHashMap.get(storeFrontData.TESTFTPPATH)
        self.testFtpUserName = storeHashMap.get(storeFrontData.TESTFTPUSERNAME)
        self.testFtpPassword = storeHashMap.get(storeFrontData.TESTFTPPASSWORD)
        self.timeCreated = storeHashMap.get(EntryData.getInstance().TIMECREATED)
        self.lastModified = storeHashMap.get(EntryData.getInstance().LASTMODIFIED)
    

    def getTestHtmlPath(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        return (_js if [_js for _js in (URLGLOBALS.getTestHtmlPath(),)][0] is not None else "null") + (_js if [_js for _js in (self.getCurrentHostNamePath(),)][0] is not None else "null")
    

    def getCurrentHostName(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        location = None
        if java_predicate(URLGLOBALS, "isTestingMode"):
            location = self.getTestHostName()
        else:
            location = self.getHostName()
        return location
    

    def getCurrentHostNamePath(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        location = None
        if java_predicate(URLGLOBALS, "isTestingMode"):
            location = self.getTestHostNamePath()
        else:
            location = self.getHostNamePath()
        return location
    

    def getCurrentHomeHostName(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        location = None
        if java_predicate(URLGLOBALS, "isTestingMode"):
            location = self.getTestHomeHostName()
        else:
            location = self.getHomeHostName()
        return location
    

    def getCurrentHomeHostNamePath(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        location = None
        if java_predicate(URLGLOBALS, "isTestingMode"):
            location = self.getTestHomeHostNamePath()
        else:
            location = self.getHomeHostNamePath()
        return location
    

    def getName(self):
        return self.name
    

    def getUserName(self):
        return self.userName
    

    def getBasketName(self):
        return self.basketName
    

    def getHomeHostName(self):
        return self.homeHostName
    

    def getHomeHostNamePath(self):
        return self.homeHostNamePath
    

    def getHostName(self):
        return self.hostName
    

    def getHostNamePath(self):
        return self.hostNamePath
    

    def getTestHomeHostName(self):
        return self.testHomeHostName
    

    def getTestHomeHostNamePath(self):
        return self.testHomeHostNamePath
    

    def getTestHostName(self):
        return self.testHostName
    

    def getTestHostNamePath(self):
        return self.testHostNamePath
    

    def getStaticPath(self):
        return self.staticPath
    

    def getCategoryPath(self):
        return self.categoryPath
    

    def getInventoryControl(self):
        return self.inventoryControl
    

    # throws Exception
    def getSubStores(self):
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
    

    def getPackageLocation(self):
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
        return self.ftpPath
    

    def getTestFtpPath(self):
        return self.testFtpPath
    

    def getTimeCreated(self):
        return self.timeCreated
    

    def getLastModified(self):
        return self.lastModified
# from java.util.HashMap import HashMap
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.logic.string.tokens.Tokenizer import Tokenizer
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS


