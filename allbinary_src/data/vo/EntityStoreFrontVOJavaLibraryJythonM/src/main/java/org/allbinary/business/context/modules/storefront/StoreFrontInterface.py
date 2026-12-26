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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    

    @java_hints(contextConfigurationInterface="ContextConfigurationInterface")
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
    

    @java_hints(value="str")
    def setName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setBasketName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setHomeHostName(self, value):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(value="str")
    def setHomeHostNamePath(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setHostName(self, value):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(value="str")
    def setHostNamePath(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setTestHomeHostName(self, value):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(value="str")
    def setTestHomeHostNamePath(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setTestHostName(self, value):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(value="str")
    def setTestHostNamePath(self, value):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(value="str")
    def setImagePath(self, value):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(value="str")
    def setStaticPath(self, value):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(value="str")
    def setCategoryPath(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setPackageLocation(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setInventoryControl(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setFtp(self, value):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(value="str")
    def setFtpPath(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setFtpUserName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setFtpPassword(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setTestFtp(self, value):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(value="str")
    def setTestFtpPath(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setTestFtpUserName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setTestFtpPassword(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setTimeCreated(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setLastModified(self, value):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(current="int", total="int")
    def install(self, current, total):
        raise NotImplementedError()
# from org.allbinary.business.context.configuration.ContextConfigurationInterface import ContextConfigurationInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList


