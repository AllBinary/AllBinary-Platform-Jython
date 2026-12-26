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
# package org.allbinary.business.installer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class InitializerDatabase(object):
    MAXDB = 30
    MAX = 16
    MIN = 4
    MINPASSWORD = 0

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "adminDbUserName" not in vars(self): self.adminDbUserName = None
        if "adminDbPassword" not in vars(self): self.adminDbPassword = None
        if "adminJdbcDriver" not in vars(self): self.adminJdbcDriver = None
        if "adminSchema" not in vars(self): self.adminSchema = None
        if "adminServer" not in vars(self): self.adminServer = None
        if "adminPort" not in vars(self): self.adminPort = None
        if "initDb" not in vars(self): self.initDb = None

    def __init__(self, *args):
        if len(args) == 2:
            InitializerDatabase.__jconstructor2(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or any(base.__name__ == "AbeClientInformationInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "Map" for base in type(args[1]).__mro__)):
            InitializerDatabase._constructor2_1(self, *args)
        else:
            InitializerDatabase._constructor2_2(self, *args)
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", map="Map")
    def _constructor2_1(self, abeClientInformation, map):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Map import Map
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        InitializerDatabase._init_fields(self)
        stringBuffer = StringMaker()
        hashMap = StdUtil.getInstance().createHashMap()
        keys = map.keySet()
        keyArray = keys.toArray()
        size = len(keyArray)
        for index in range(0, size):
            key = keyArray[index]
            values = map.get(key)
            hashMap.put(java_new_string(key), java_new_string(values[0]))
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append("key: ")
            stringBuffer.append(key)
            stringBuffer.append(" Value: ")
            stringBuffer.append(values[0])
            self.logUtil.putF(unicode(stringBuffer), self, "getFormData()")
        self.getFormData(abeClientInformation, hashMap)
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", initHashMap="HashMap")
    def _constructor2_2(self, abeClientInformation, initHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        InitializerDatabase._init_fields(self)
        self.getFormData(abeClientInformation, initHashMap)
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", hashMap="HashMap")
    def getFormData(self, abeClientInformation, hashMap):
        from ab.org.allbinary.business.installer.InitializerData import InitializerData
        from ab.org.allbinary.business.installer.DynamicInitDb import DynamicInitDb
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.init.db.DatabaseConnectionInfoInterface import DatabaseConnectionInfoInterface
        from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        try:
            initializerData = InitializerData.getInstance()
            self.setAdminDbUserName(hashMap.get(initializerData.DBUSER))
            self.setAdminDbPassword(hashMap.get(initializerData.DBPASSWORD))
            self.setAdminJdbcDriver(hashMap.get(initializerData.ADMINJDBCDRIVER))
            self.setAdminSchema(hashMap.get(initializerData.ADMINSCHEMA))
            self.setAdminServer(hashMap.get(initializerData.ADMINSERVER))
            self.setAdminPort(hashMap.get(initializerData.ADMINPORT))
            dbConnectionInfo = DbConnectionInfo()
            adminDbName = StringUtil.getInstance().EMPTY_STRING
            dbConnectionInfo.setJdbcDriver(self.getAdminJdbcDriver())
            dbConnectionInfo.setName(adminDbName)
            dbConnectionInfo.setUserName(self.getAdminDbUserName())
            dbConnectionInfo.setPassword(self.getAdminDbPassword())
            dbConnectionInfo.setSchema(self.getAdminSchema())
            dbConnectionInfo.setServer(self.getAdminServer())
            dbConnectionInfo.setPort(self.getAdminPort())
            self.initDb = DynamicInitDb(abeClientInformation, dbConnectionInfo)
        except Exception as e:
            self.logUtil.put("Unable to get form data", self, "getFormData()", e)
    

    @java_hints(jdbcDriverClassPathString="str")
    def isJdbcDriverValid(self, jdbcDriverClassPathString):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            (lambda jname: getattr(__import__("ab." + (jname), fromlist=["*"]), jname.rsplit(".", 1)[-1]))(jdbcDriverClassPathString).newInstance()
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.IS_VALID, e)
            return False
    

    def isValid(self):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        isValid = True
        if not (self.isJdbcDriverValid(self.adminJdbcDriver)):
            isValid = False
        stringValidationUtil = StringValidationUtil.getInstance()
        if not (stringValidationUtil.isValidRequired(self.adminDbUserName, InitializerDatabase.MIN, InitializerDatabase.MAX)):
            isValid = False
        if not (stringValidationUtil.isValidNotRequired(self.adminDbPassword, InitializerDatabase.MINPASSWORD, InitializerDatabase.MAX)):
            isValid = False
        return isValid
    

    @java_hints(jdbcDriver="str")
    def getJdbcDriverValidationInfo(self, jdbcDriver):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("The JDBC driver (")
        stringBuffer.append(jdbcDriver)
        stringBuffer.append(") you have provided is not valid.<br/>")
        return unicode(stringBuffer)
    

    def getInvalidInfo(self):
        from ab.org.allbinary.business.installer.InitializerData import InitializerData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        isValid = True
        isJdbcDriversValid = True
        stringBuffer = StringMaker()
        if not (self.isJdbcDriverValid(self.adminJdbcDriver)):
            isJdbcDriversValid = False
            stringBuffer.append(self.getJdbcDriverValidationInfo(self.getAdminJdbcDriver()))
        stringValidationUtil = StringValidationUtil.getInstance()
        if not (stringValidationUtil.isValidRequired(self.adminDbUserName, InitializerDatabase.MIN, InitializerDatabase.MAX)):
            stringBuffer.append("Admin username should be < " + unicode(InitializerDatabase.MAX) + " and > " + unicode(InitializerDatabase.MIN) + " characters in length.<br />")
        if not (stringValidationUtil.isValidNotRequired(self.adminDbPassword, InitializerDatabase.MINPASSWORD, InitializerDatabase.MAX)):
            stringBuffer.append("Admin password should be < " + unicode(InitializerDatabase.MAX) + " and > " + unicode(InitializerDatabase.MINPASSWORD) + " characters in length.<br />")
        if not (isJdbcDriversValid):
            stringBuffer.append(InitializerData.getInstance().getJdbcDriverSolutionInfo())
        return unicode(stringBuffer)
    

    def createUsers(self):
        try:
            self.initDb.addUsers()
            return True
        except Exception as e:
            self.logUtil.put("Unable to Create Users", self, "createUsers()", e)
            return False
    

    def createDatabases(self):
        try:
            self.initDb.addDatabases()
            return True
        except Exception as e:
            self.logUtil.put("Unable to Create Databases", self, "createDatabases()", e)
            return False
    

    def createTables(self):
        try:
            self.initDb.addTables()
            return True
        except Exception as e:
            self.logUtil.put("Unable to Create Tables", self, "createTables()", e)
            return False
    

    def getAdminDbUserName(self):
        return self.adminDbUserName
    

    @java_hints(adminDbUserName="str")
    def setAdminDbUserName(self, adminDbUserName):
        self.adminDbUserName = adminDbUserName
    

    def getAdminDbPassword(self):
        return self.adminDbPassword
    

    @java_hints(adminDbPassword="str")
    def setAdminDbPassword(self, adminDbPassword):
        self.adminDbPassword = adminDbPassword
    

    def getAdminJdbcDriver(self):
        return self.adminJdbcDriver
    

    @java_hints(adminJdbcDriver="str")
    def setAdminJdbcDriver(self, adminJdbcDriver):
        self.adminJdbcDriver = adminJdbcDriver
    

    def getAdminSchema(self):
        return self.adminSchema
    

    @java_hints(adminSchema="str")
    def setAdminSchema(self, adminSchema):
        self.adminSchema = adminSchema
    

    def getAdminServer(self):
        return self.adminServer
    

    @java_hints(adminServer="str")
    def setAdminServer(self, adminServer):
        self.adminServer = adminServer
    

    def getAdminPort(self):
        return self.adminPort
    

    @java_hints(adminPort="str")
    def setAdminPort(self, adminPort):
        self.adminPort = adminPort
# from java.util.HashMap import HashMap
# from java.util.Map import Map
# from java.util.Set import Set
# from org.allbinary.business.init.db.DatabaseConnectionInfoInterface import DatabaseConnectionInfoInterface
# from org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


