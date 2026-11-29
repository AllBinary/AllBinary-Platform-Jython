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
# package org.allbinary.business.user

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
from ab.org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface


# Java interface
@java_inherited_overloads
class UserInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(TableMappingInterface, ValidationInterface))
    

    def setUserName(self, value):
        raise NotImplementedError()
    

    def setPrefixName(self, value):
        raise NotImplementedError()
    

    def setFirstName(self, value):
        raise NotImplementedError()
    

    def setLastName(self, value):
        raise NotImplementedError()
    

    def setMiddleName(self, value):
        raise NotImplementedError()
    

    def setSuffixName(self, value):
        raise NotImplementedError()
    

    def setCompany(self, value):
        raise NotImplementedError()
    

    def setPositionAtCompany(self, value):
        raise NotImplementedError()
    

    def setMainEmail(self, value):
        raise NotImplementedError()
    

    def setSecondaryEmail(self, value):
        raise NotImplementedError()
    

    def setHomePhone(self, value):
        raise NotImplementedError()
    

    def setCellPhone(self, value):
        raise NotImplementedError()
    

    def setWorkPhone(self, value):
        raise NotImplementedError()
    

    def setOtherContact(self, value):
        raise NotImplementedError()
    

    def setElectronicContact(self, value):
        raise NotImplementedError()
    

    def setFax(self, value):
        raise NotImplementedError()
    

    def setRole(self, aRole):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        raise NotImplementedError()
    

    def setEncryption(self, value):
        raise NotImplementedError()
    

    def setSecret(self, value):
        raise NotImplementedError()
    

    def setPassword(self, value):
        raise NotImplementedError()
    

    def setPermissions(self, value):
        raise NotImplementedError()
    

    def enable(self):
        raise NotImplementedError()
    

    def setEnable(self, enable):
        raise NotImplementedError()
    

    def getUserName(self):
        raise NotImplementedError()
    

    def getPrefixName(self):
        raise NotImplementedError()
    

    def getFirstName(self):
        raise NotImplementedError()
    

    def getLastName(self):
        raise NotImplementedError()
    

    def getMiddleName(self):
        raise NotImplementedError()
    

    def getSuffixName(self):
        raise NotImplementedError()
    

    def getCompany(self):
        raise NotImplementedError()
    

    def getPositionAtCompany(self):
        raise NotImplementedError()
    

    def getMainEmail(self):
        raise NotImplementedError()
    

    def getSecondaryEmail(self):
        raise NotImplementedError()
    

    def getHomePhone(self):
        raise NotImplementedError()
    

    def getCellPhone(self):
        raise NotImplementedError()
    

    def getWorkPhone(self):
        raise NotImplementedError()
    

    def getOtherContact(self):
        raise NotImplementedError()
    

    def getElectronicContact(self):
        raise NotImplementedError()
    

    def getFax(self):
        raise NotImplementedError()
    

    def getRole(self):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        raise NotImplementedError()
    

    def getEncryption(self):
        raise NotImplementedError()
    

    def getSecret(self):
        raise NotImplementedError()
    

    def getPassword(self):
        raise NotImplementedError()
    

    def getPermissions(self):
        raise NotImplementedError()
    

    def getUserConfigurationInterface(self):
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationInterface import UserConfigurationInterface
        raise NotImplementedError()
    

    def setUserConfigurationInterface(self, userConfigurationInterface):
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationInterface import UserConfigurationInterface
        raise NotImplementedError()
    

    def toPasswordHashMap(self):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
    

    def validateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        raise NotImplementedError()
    

    def updateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        raise NotImplementedError()
    

    def isSessionValid(self):
        raise NotImplementedError()
# from java.util.HashMap import HashMap
# from org.allbinary.business.user.modules.configuration.UserConfigurationInterface import UserConfigurationInterface
# from org.allbinary.business.user.role.UserRole import UserRole
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface


