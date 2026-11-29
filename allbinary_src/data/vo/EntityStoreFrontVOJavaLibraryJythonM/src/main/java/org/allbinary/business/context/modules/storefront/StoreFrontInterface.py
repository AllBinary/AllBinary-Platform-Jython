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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface


# Java interface
@java_inherited_overloads
class StoreFrontInterface(TableMappingInterface):
    

    def isNameValid(self):
        raise NotImplementedError()
    

    def isValid(self):
        raise NotImplementedError()
    

    def nameValidationInfo(self):
        raise NotImplementedError()
    

    def validationInfo(self):
        raise NotImplementedError()
    

    def getTestHtmlPath(self):
        raise NotImplementedError()
    

    def getCurrentHostName(self):
        raise NotImplementedError()
    

    def getCurrentHostNamePath(self):
        raise NotImplementedError()
    

    def getCurrentHomeHostName(self):
        raise NotImplementedError()
    

    def getCurrentHomeHostNamePath(self):
        raise NotImplementedError()
    

    def getName(self):
        raise NotImplementedError()
    

    def getBasketName(self):
        raise NotImplementedError()
    

    def getHomeHostName(self):
        raise NotImplementedError()
    

    def getHomeHostNamePath(self):
        raise NotImplementedError()
    

    def getHostName(self):
        raise NotImplementedError()
    

    def getHostNamePath(self):
        raise NotImplementedError()
    

    def getTestHomeHostName(self):
        raise NotImplementedError()
    

    def getTestHomeHostNamePath(self):
        raise NotImplementedError()
    

    def getTestHostName(self):
        raise NotImplementedError()
    

    def getTestHostNamePath(self):
        raise NotImplementedError()
    

    def getStaticPath(self):
        raise NotImplementedError()
    

    def getCategoryPath(self):
        raise NotImplementedError()
    

    # throws Exception
    def getSubStores(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    def getTagLocation(self):
        raise NotImplementedError()
    

    def getPackageLocation(self):
        raise NotImplementedError()
    

    def getInventoryControl(self):
        raise NotImplementedError()
    

    def getContextConfigurationInterface(self):
        from ab.org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface
        raise NotImplementedError()
    

    def setContextConfigurationInterface(self, contextConfigurationInterface):
        from ab.org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface
        raise NotImplementedError()
    

    def getFtp(self):
        raise NotImplementedError()
    

    def getFtpPath(self):
        raise NotImplementedError()
    

    def getFtpUserName(self):
        raise NotImplementedError()
    

    def getFtpPassword(self):
        raise NotImplementedError()
    

    def getTestFtp(self):
        raise NotImplementedError()
    

    def getTestFtpPath(self):
        raise NotImplementedError()
    

    def getTestFtpUserName(self):
        raise NotImplementedError()
    

    def getTestFtpPassword(self):
        raise NotImplementedError()
    

    def getTimeCreated(self):
        raise NotImplementedError()
    

    def getLastModified(self):
        raise NotImplementedError()
    

    def setName(self, value):
        raise NotImplementedError()
    

    def setBasketName(self, value):
        raise NotImplementedError()
    

    def setHomeHostName(self, value):
        raise NotImplementedError()
    

    # throws Exception
    def setHomeHostNamePath(self, value):
        raise NotImplementedError()
    

    def setHostName(self, value):
        raise NotImplementedError()
    

    # throws Exception
    def setHostNamePath(self, value):
        raise NotImplementedError()
    

    def setTestHomeHostName(self, value):
        raise NotImplementedError()
    

    # throws Exception
    def setTestHomeHostNamePath(self, value):
        raise NotImplementedError()
    

    def setTestHostName(self, value):
        raise NotImplementedError()
    

    # throws Exception
    def setTestHostNamePath(self, value):
        raise NotImplementedError()
    

    # throws Exception
    def setImagePath(self, value):
        raise NotImplementedError()
    

    # throws Exception
    def setStaticPath(self, value):
        raise NotImplementedError()
    

    # throws Exception
    def setCategoryPath(self, value):
        raise NotImplementedError()
    

    def setPackageLocation(self, value):
        raise NotImplementedError()
    

    def setInventoryControl(self, value):
        raise NotImplementedError()
    

    def setFtp(self, value):
        raise NotImplementedError()
    

    # throws Exception
    def setFtpPath(self, value):
        raise NotImplementedError()
    

    def setFtpUserName(self, value):
        raise NotImplementedError()
    

    def setFtpPassword(self, value):
        raise NotImplementedError()
    

    def setTestFtp(self, value):
        raise NotImplementedError()
    

    # throws Exception
    def setTestFtpPath(self, value):
        raise NotImplementedError()
    

    def setTestFtpUserName(self, value):
        raise NotImplementedError()
    

    def setTestFtpPassword(self, value):
        raise NotImplementedError()
    

    def setTimeCreated(self, value):
        raise NotImplementedError()
    

    def setLastModified(self, value):
        raise NotImplementedError()
    

    # throws Exception
    def install(self, current, total):
        raise NotImplementedError()
# from org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList


