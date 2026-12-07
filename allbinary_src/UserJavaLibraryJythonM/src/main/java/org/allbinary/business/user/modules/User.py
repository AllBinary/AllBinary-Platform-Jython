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
# package org.allbinary.business.user.modules

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.util.Date import Date
from ab.org.allbinary.business.user.UserInterface import UserInterface


class User(UserInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "userName" not in vars(self): self.userName = None
        if "prefixName" not in vars(self): self.prefixName = None
        if "firstName" not in vars(self): self.firstName = None
        if "lastName" not in vars(self): self.lastName = None
        if "middleName" not in vars(self): self.middleName = None
        if "suffixName" not in vars(self): self.suffixName = None
        if "company" not in vars(self): self.company = None
        if "positionAtCompany" not in vars(self): self.positionAtCompany = None
        if "mainEmail" not in vars(self): self.mainEmail = None
        if "secondaryEmail" not in vars(self): self.secondaryEmail = None
        if "homePhone" not in vars(self): self.homePhone = None
        if "cellPhone" not in vars(self): self.cellPhone = None
        if "workPhone" not in vars(self): self.workPhone = None
        if "otherContact" not in vars(self): self.otherContact = None
        if "electronicDevice" not in vars(self): self.electronicDevice = None
        if "fax" not in vars(self): self.fax = None
        if "role" not in vars(self): self.role = None
        if "encryption" not in vars(self): self.encryption = None
        if "secret" not in vars(self): self.secret = None
        if "password" not in vars(self): self.password = None
        if "enable_field" not in vars(self): self.enable_field = None
        if "permissions" not in vars(self): self.permissions = None
        if "userConfigurationInterface" not in vars(self): self.userConfigurationInterface = None

    def __init__(self, *args):
        if len(args) == 0:
            User._constructor0(self, *args)
        elif len(args) == 1:
            User.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "HttpServletRequest" for base in type(args[0]).__mro__)):
            User._constructor1_1(self, *args)
        else:
            User._constructor1_2(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationInterfaceFactory import UserConfigurationInterfaceFactory
        from ab.org.allbinary.business.user.password.Password import Password
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        User._init_fields(self)
        self.userConfigurationInterface = UserConfigurationInterfaceFactory.getInstance()
        self.password = Password(StringUtil.getInstance().EMPTY_STRING)
    

    def _constructor1_1(self, request):
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationInterfaceFactory import UserConfigurationInterfaceFactory
        from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams
        User._init_fields(self)
        self.getFormData(RequestParams(request).toHashMap())
        self.userConfigurationInterface = UserConfigurationInterfaceFactory.getInstance(self.getRole())
    

    def _constructor1_2(self, userHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationInterfaceFactory import UserConfigurationInterfaceFactory
        User._init_fields(self)
        self.getFormData(userHashMap)
        self.userConfigurationInterface = UserConfigurationInterfaceFactory.getInstance(self.getRole())
    

    # throws Exception
    def getFormData(self, userHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.password.Password import Password
        from ab.org.allbinary.business.user.role.UserRoleB import UserRoleB
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        from ab.org.allbinary.business.user.username.UserName import UserName
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        self.userName = UserName(userHashMap).get()
        stringUtil = StringUtil.getInstance()
        passwordString = stringUtil.getNonNull(userHashMap.get(UserData.PASSWORD))
        stringValidationUtil = StringValidationUtil.getInstance()
        if stringValidationUtil.isEmpty(self.userName) and stringValidationUtil.isEmpty(passwordString):
            self.userName = stringUtil.getNonNull(userHashMap.get(WeblisketSessionData.REMOVABLEUSERNAME))
            passwordString = stringUtil.getNonNull(userHashMap.get(WeblisketSessionData.REMOVABLEPASSWORD))
        encryption = stringUtil.getNonNull(userHashMap.get(EntryData.getInstance().ENCRYPTION))
        secret = stringUtil.getNonNull(userHashMap.get(UserData.SECRET))
        self.password = Password(passwordString)
        self.prefixName = stringUtil.getNonNull(userHashMap.get(UserData.PREFIXNAME))
        self.firstName = stringUtil.getNonNull(userHashMap.get(UserData.FIRSTNAME))
        self.lastName = stringUtil.getNonNull(userHashMap.get(UserData.LASTNAME))
        self.middleName = stringUtil.getNonNull(userHashMap.get(UserData.MIDDLENAME))
        self.suffixName = stringUtil.getNonNull(userHashMap.get(UserData.SUFFIXNAME))
        self.company = stringUtil.getNonNull(userHashMap.get(UserData.COMPANY))
        self.positionAtCompany = stringUtil.getNonNull(userHashMap.get(UserData.POSITIONATCOMPANY))
        self.mainEmail = stringUtil.getNonNull(userHashMap.get(UserData.MAINEMAIL))
        self.secondaryEmail = stringUtil.getNonNull(userHashMap.get(UserData.SECONDARYEMAIL))
        self.homePhone = stringUtil.getNonNull(userHashMap.get(UserData.HOMEPHONE))
        self.cellPhone = stringUtil.getNonNull(userHashMap.get(UserData.CELLPHONE))
        self.workPhone = stringUtil.getNonNull(userHashMap.get(UserData.WORKPHONE))
        self.otherContact = stringUtil.getNonNull(userHashMap.get(UserData.OTHERCONTACT))
        self.electronicDevice = stringUtil.getNonNull(userHashMap.get(UserData.ELECTRONICDEVICE))
        self.fax = stringUtil.getNonNull(userHashMap.get(UserData.FAX))
        self.role = UserRoleB.getRole(userHashMap.get(unicode(UserRoleData.NAME)))
        self.permissions = stringUtil.getNonNull(userHashMap.get(UserData.PERMISSIONS))
        if not (stringValidationUtil.isEmpty(self.permissions)) and ((self.permissions > StoreFrontData.getInstance().NAME) - (self.permissions < StoreFrontData.getInstance().NAME)) == 0:
            self.permissions = stringUtil.getNonNull(userHashMap.get(StoreFrontData.getInstance().NAME))
        elif self.permissions is None:
            self.permissions = "No Permissions"
        self.enable_field = stringUtil.getNonNull(userHashMap.get(EntryData.getInstance().ENABLE))
    

    def isValid(self):
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.username.UserName import UserName
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            valid = True
            if not (UserName.getInstance().isValid(self.userName)):
                valid = False
            if not (java_predicate(self.password, "isValid")):
                valid = False
            stringValidationUtil = StringValidationUtil.getInstance()
            if not (stringValidationUtil.isValidRequired(self.firstName, 1, UserData.MAXLEN)):
                valid = False
            if not (stringValidationUtil.isValidRequired(self.lastName, 1, UserData.MAXLEN)):
                valid = False
            if not (stringValidationUtil.isValidRequired(self.mainEmail, 1, UserData.MAXLEN)) or self.mainEmail.find("@") == -1:
                valid = False
            return valid
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VALIDATIONERROR):
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put("Failed to validate form", self, commonStrings.IS_VALID, e)
            return False
    

    def validationInfo(self):
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.username.UserName import UserName
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringValidationUtil = StringValidationUtil.getInstance()
            stringBuffer = StringMaker()
            stringBuffer.append(UserName.getValidationInfo(self.userName))
            stringBuffer.append(self.password.getValidationInfo())
            if not (stringValidationUtil.isValidRequired(self.firstName, 1, UserData.MAXLEN)):
                stringBuffer.append("Please enter a valid First Name.<br />")
            if not (stringValidationUtil.isValidRequired(self.lastName, 1, UserData.MAXLEN)):
                stringBuffer.append("Please enter a valid Last Name.<br />")
            if not (stringValidationUtil.isValidRequired(self.mainEmail, 1, UserData.MAXLEN)) or self.mainEmail.find("@") == -1:
                stringBuffer.append("Please enter a valid email address.<br />")
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "Error Validating Form"
    

    def setUserName(self, value):
        self.userName = value
    

    def setPrefixName(self, value):
        self.prefixName = value
    

    def setFirstName(self, value):
        self.firstName = value
    

    def setLastName(self, value):
        self.lastName = value
    

    def setMiddleName(self, value):
        self.middleName = value
    

    def setSuffixName(self, value):
        self.suffixName = value
    

    def setCompany(self, value):
        self.company = value
    

    def setPositionAtCompany(self, value):
        self.positionAtCompany = value
    

    def setMainEmail(self, value):
        self.mainEmail = value
    

    def setSecondaryEmail(self, value):
        self.secondaryEmail = value
    

    def setHomePhone(self, value):
        self.homePhone = value
    

    def setCellPhone(self, value):
        self.cellPhone = value
    

    def setWorkPhone(self, value):
        self.workPhone = value
    

    def setOtherContact(self, value):
        self.otherContact = value
    

    def setElectronicContact(self, value):
        self.electronicDevice = value
    

    def setFax(self, value):
        self.fax = value
    

    def setRole(self, role):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        self.role = role
    

    def setPermissions(self, value):
        self.permissions = value
    

    def setEncryption(self, value):
        self.encryption = value
    

    def setSecret(self, value):
        self.secret = value
    

    def setPassword(self, value):
        self.password.set(value)
    

    def enable(self):
        self.setEnable("Yes")
    

    def disable(self):
        self.setEnable("No")
    

    def setEnable(self, enable):
        self.enable_field = enable
    

    def getUserName(self):
        return self.userName
    

    def getPrefixName(self):
        return self.prefixName
    

    def getFirstName(self):
        return self.firstName
    

    def getLastName(self):
        return self.lastName
    

    def getMiddleName(self):
        return self.middleName
    

    def getSuffixName(self):
        return self.suffixName
    

    def getCompany(self):
        return self.company
    

    def getPositionAtCompany(self):
        return self.positionAtCompany
    

    def getMainEmail(self):
        return self.mainEmail
    

    def getSecondaryEmail(self):
        return self.secondaryEmail
    

    def getHomePhone(self):
        return self.homePhone
    

    def getCellPhone(self):
        return self.cellPhone
    

    def getWorkPhone(self):
        return self.workPhone
    

    def getOtherContact(self):
        return self.otherContact
    

    def getElectronicContact(self):
        return self.electronicDevice
    

    def getFax(self):
        return self.fax
    

    def getRole(self):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        return self.role
    

    def getPermissions(self):
        return self.permissions
    

    def getEncryption(self):
        return self.encryption
    

    def getSecret(self):
        return self.secret
    

    def getPassword(self):
        return self.password.get()
    

    # throws Exception
    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationDomDocumentMapping import UserConfigurationDomDocumentMapping
        values = BasicArrayListD()
        values.add(self.userName)
        values.add(self.prefixName)
        values.add(self.firstName)
        values.add(self.lastName)
        values.add(self.middleName)
        values.add(self.suffixName)
        values.add(self.company)
        values.add(self.positionAtCompany)
        values.add(self.mainEmail)
        values.add(self.secondaryEmail)
        values.add(self.homePhone)
        values.add(self.cellPhone)
        values.add(self.workPhone)
        values.add(self.otherContact)
        values.add(self.electronicDevice)
        values.add(self.fax)
        values.add(unicode(self.getRole()))
        userConfigurationDomDocumentMapping = UserConfigurationDomDocumentMapping(self.getUserConfigurationInterface())
        values.add(userConfigurationDomDocumentMapping.toDomDocumentString())
        values.add(self.permissions)
        values.addAllList(self.password.toVector(self.secret))
        values.add(self.enable_field)
        calendar = Calendar.getInstance()
        time = unicode(unicode(int(calendar.getTimeInMillis())))
        values.add(time)
        values.add(time)
        return values
    

    # throws Exception
    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationDomDocumentMapping import UserConfigurationDomDocumentMapping
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        values = StdUtil.getInstance().createHashMap()
        values.put(UserData.USERNAME, self.userName)
        values.put(UserData.PREFIXNAME, self.prefixName)
        values.put(UserData.FIRSTNAME, self.firstName)
        values.put(UserData.LASTNAME, self.lastName)
        values.put(UserData.MIDDLENAME, self.middleName)
        values.put(UserData.SUFFIXNAME, self.suffixName)
        values.put(UserData.COMPANY, self.company)
        values.put(UserData.POSITIONATCOMPANY, self.positionAtCompany)
        values.put(UserData.MAINEMAIL, self.mainEmail)
        values.put(UserData.SECONDARYEMAIL, self.secondaryEmail)
        values.put(UserData.HOMEPHONE, self.homePhone)
        values.put(UserData.CELLPHONE, self.cellPhone)
        values.put(UserData.WORKPHONE, self.workPhone)
        values.put(UserData.OTHERCONTACT, self.otherContact)
        values.put(UserData.ELECTRONICDEVICE, self.electronicDevice)
        values.put(UserData.FAX, self.fax)
        if self.getRole() is not None:
            values.put(unicode(UserRoleData.NAME), unicode(self.getRole()))
        userConfigurationDomDocumentMapping = UserConfigurationDomDocumentMapping(self.getUserConfigurationInterface())
        values.put(UserData.CONFIGURATION, userConfigurationDomDocumentMapping.toDomDocumentString())
        values.put(UserData.PERMISSIONS, self.permissions)
        values.putAll(self.password.toHashMap(self.secret))
        values.put(EntryData.getInstance().ENABLE, self.enable_field)
        calendar = Calendar.getInstance()
        time = unicode(unicode(int(calendar.getTimeInMillis())))
        values.put(EntryData.getInstance().LASTMODIFIED, time)
        return values
    

    def toPasswordHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.password.toHashMap(self.secret)
    

    def validateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        weblisketSession.setAuthenticated()
        weblisketSession.setRole(self.getRole())
        weblisketSession.setUserName(self.getUserName())
    

    def updateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        pass
    

    def isSessionValid(self):
        return True
    

    # throws Exception
    def getKey(self):
        return self.userName
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    def getUserConfigurationInterface(self):
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationInterface import UserConfigurationInterface
        return self.userConfigurationInterface
    

    def setUserConfigurationInterface(self, userConfigurationInterface):
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationInterface import UserConfigurationInterface
        self.userConfigurationInterface = userConfigurationInterface
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.modules.configuration.UserConfigurationDomDocumentMapping import UserConfigurationDomDocumentMapping
# from org.allbinary.business.user.modules.configuration.UserConfigurationInterface import UserConfigurationInterface
# from org.allbinary.business.user.modules.configuration.UserConfigurationInterfaceFactory import UserConfigurationInterfaceFactory
# from org.allbinary.business.user.password.Password import Password
# from org.allbinary.business.user.role.UserRole import UserRole
# from org.allbinary.business.user.role.UserRoleB import UserRoleB
# from org.allbinary.business.user.role.UserRoleData import UserRoleData
# from org.allbinary.business.user.username.UserName import UserName
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.request.RequestParams import RequestParams
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


