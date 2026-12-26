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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
from ab.org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface


# Java interface
@java_inherited_overloads
class UserInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(TableMappingInterface, ValidationInterface))
    

    @java_hints(value="str")
    def setUserName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setPrefixName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setFirstName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setLastName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setMiddleName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setSuffixName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setCompany(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setPositionAtCompany(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setMainEmail(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setSecondaryEmail(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setHomePhone(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setCellPhone(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setWorkPhone(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setOtherContact(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setElectronicContact(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setFax(self, value):
        raise NotImplementedError()
    

    @java_hints(aRole="UserRole")
    def setRole(self, aRole):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setEncryption(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setSecret(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setPassword(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setPermissions(self, value):
        raise NotImplementedError()
    

    def enable(self):
        raise NotImplementedError()
    

    @java_hints(enable="str")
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
    

    @java_hints(userConfigurationInterface="UserConfigurationInterface")
    def setUserConfigurationInterface(self, userConfigurationInterface):
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationInterface import UserConfigurationInterface
        raise NotImplementedError()
    

    def toPasswordHashMap(self):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
    

    @java_hints(weblisketSession="WeblisketSessionInterface")
    def validateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        raise NotImplementedError()
    

    @java_hints(weblisketSession="WeblisketSessionInterface")
    def updateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        raise NotImplementedError()
    

    def isSessionValid(self):
        raise NotImplementedError()
# from java.util.HashMap import HashMap
# from org.allbinary.business.user.modules.configuration.UserConfigurationInterface import UserConfigurationInterface
# from org.allbinary.business.user.role.UserRole import UserRole
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface


