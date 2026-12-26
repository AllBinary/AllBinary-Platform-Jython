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


class Initializer(object):
    MAXDB = 30
    MAX = 16
    MIN = 4
    MINPASSWORD = 0

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "userJdbcDriver" not in vars(self): self.userJdbcDriver = None
        if "userName" not in vars(self): self.userName = None
        if "userUserName" not in vars(self): self.userUserName = None
        if "userPassword" not in vars(self): self.userPassword = None
        if "userSchema" not in vars(self): self.userSchema = None
        if "userServer" not in vars(self): self.userServer = None
        if "userPort" not in vars(self): self.userPort = None
        if "historyJdbcDriver" not in vars(self): self.historyJdbcDriver = None
        if "historyName" not in vars(self): self.historyName = None
        if "historyUserName" not in vars(self): self.historyUserName = None
        if "historyPassword" not in vars(self): self.historyPassword = None
        if "historySchema" not in vars(self): self.historySchema = None
        if "historyServer" not in vars(self): self.historyServer = None
        if "historyPort" not in vars(self): self.historyPort = None
        if "logJdbcDriver" not in vars(self): self.logJdbcDriver = None
        if "logName" not in vars(self): self.logName = None
        if "logUserName" not in vars(self): self.logUserName = None
        if "logPassword" not in vars(self): self.logPassword = None
        if "logSchema" not in vars(self): self.logSchema = None
        if "logServer" not in vars(self): self.logServer = None
        if "logPort" not in vars(self): self.logPort = None
        if "inventoryJdbcDriver" not in vars(self): self.inventoryJdbcDriver = None
        if "inventoryName" not in vars(self): self.inventoryName = None
        if "inventoryUserName" not in vars(self): self.inventoryUserName = None
        if "inventoryPassword" not in vars(self): self.inventoryPassword = None
        if "inventorySchema" not in vars(self): self.inventorySchema = None
        if "inventoryServer" not in vars(self): self.inventoryServer = None
        if "inventoryPort" not in vars(self): self.inventoryPort = None
        if "staticPagesJdbcDriver" not in vars(self): self.staticPagesJdbcDriver = None
        if "staticPagesName" not in vars(self): self.staticPagesName = None
        if "staticPagesUserName" not in vars(self): self.staticPagesUserName = None
        if "staticPagesPassword" not in vars(self): self.staticPagesPassword = None
        if "staticPagesSchema" not in vars(self): self.staticPagesSchema = None
        if "staticPagesServer" not in vars(self): self.staticPagesServer = None
        if "staticPagesPort" not in vars(self): self.staticPagesPort = None

    def __init__(self, *args):
        if len(args) == 1:
            Initializer.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Map" for base in type(args[0]).__mro__)):
            Initializer._constructor1_1(self, *args)
        else:
            Initializer._constructor1_2(self, *args)
    

    @java_hints(map="Map")
    def _constructor1_1(self, map):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Map import Map
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        Initializer._init_fields(self)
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
        self.getFormData(hashMap)
    

    @java_hints(initHashMap="HashMap")
    def _constructor1_2(self, initHashMap):
        from ab.java.util.HashMap import HashMap
        Initializer._init_fields(self)
        self.getFormData(initHashMap)
    

    @java_hints(hashMap="HashMap")
    def getFormData(self, hashMap):
        from ab.org.allbinary.business.installer.InitializerData import InitializerData
        from ab.java.util.HashMap import HashMap
        try:
            initializerData = InitializerData.getInstance()
            self.userJdbcDriver = hashMap.get(initializerData.CUSTOMERJDBCDRIVER)
            self.userName = hashMap.get(initializerData.CUSTOMERNAME)
            self.userUserName = hashMap.get(initializerData.CUSTOMERUSERNAME)
            self.userPassword = hashMap.get(initializerData.CUSTOMERPASSWORD)
            self.userSchema = hashMap.get(initializerData.CUSTOMERSCHEMA)
            self.userServer = hashMap.get(initializerData.CUSTOMERSERVER)
            self.userPort = hashMap.get(initializerData.CUSTOMERPORT)
            self.historyJdbcDriver = hashMap.get(initializerData.HISTORYJDBCDRIVER)
            self.historyName = hashMap.get(initializerData.HISTORYNAME)
            self.historyUserName = hashMap.get(initializerData.HISTORYUSERNAME)
            self.historyPassword = hashMap.get(initializerData.HISTORYPASSWORD)
            self.historySchema = hashMap.get(initializerData.HISTORYSCHEMA)
            self.historyServer = hashMap.get(initializerData.HISTORYSERVER)
            self.historyPort = hashMap.get(initializerData.HISTORYPORT)
            self.logJdbcDriver = hashMap.get(initializerData.LOGJDBCDRIVER)
            self.logName = hashMap.get(initializerData.LOGNAME)
            self.logUserName = hashMap.get(initializerData.LOGUSERNAME)
            self.logPassword = hashMap.get(initializerData.LOGPASSWORD)
            self.logSchema = hashMap.get(initializerData.LOGSCHEMA)
            self.logServer = hashMap.get(initializerData.LOGSERVER)
            self.logPort = hashMap.get(initializerData.LOGPORT)
            self.inventoryJdbcDriver = hashMap.get(initializerData.INVENTORYJDBCDRIVER)
            self.inventoryName = hashMap.get(initializerData.INVENTORYNAME)
            self.inventoryUserName = hashMap.get(initializerData.INVENTORYUSERNAME)
            self.inventoryPassword = hashMap.get(initializerData.INVENTORYPASSWORD)
            self.inventorySchema = hashMap.get(initializerData.INVENTORYSCHEMA)
            self.inventoryServer = hashMap.get(initializerData.INVENTORYSERVER)
            self.inventoryPort = hashMap.get(initializerData.INVENTORYPORT)
            self.staticPagesJdbcDriver = hashMap.get(initializerData.STATICPAGESJDBCDRIVER)
            self.staticPagesName = hashMap.get(initializerData.STATICPAGESNAME)
            self.staticPagesUserName = hashMap.get(initializerData.STATICPAGESUSERNAME)
            self.staticPagesPassword = hashMap.get(initializerData.STATICPAGESPASSWORD)
            self.staticPagesSchema = hashMap.get(initializerData.STATICPAGESSCHEMA)
            self.staticPagesServer = hashMap.get(initializerData.STATICPAGESSERVER)
            self.staticPagesPort = hashMap.get(initializerData.STATICPAGESPORT)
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
        if not (self.isJdbcDriverValid(self.userJdbcDriver)):
            isValid = False
        stringValidationUtil = StringValidationUtil.getInstance()
        if not (stringValidationUtil.isValidRequired(self.userName, Initializer.MIN, Initializer.MAXDB)):
            isValid = False
        if not (stringValidationUtil.isValidRequired(self.userUserName, Initializer.MIN, Initializer.MAX)):
            isValid = False
        if not (stringValidationUtil.isValidNotRequired(self.userPassword, Initializer.MINPASSWORD, Initializer.MAX)):
            isValid = False
        if not (self.isJdbcDriverValid(self.historyJdbcDriver)):
            isValid = False
        if not (stringValidationUtil.isValidRequired(self.historyName, Initializer.MIN, Initializer.MAXDB)):
            isValid = False
        if not (stringValidationUtil.isValidRequired(self.historyUserName, Initializer.MIN, Initializer.MAX)):
            isValid = False
        if not (stringValidationUtil.isValidNotRequired(self.historyPassword, Initializer.MINPASSWORD, Initializer.MAX)):
            isValid = False
        if not (self.isJdbcDriverValid(self.logJdbcDriver)):
            isValid = False
        if not (stringValidationUtil.isValidRequired(self.logName, Initializer.MIN, Initializer.MAXDB)):
            isValid = False
        if not (stringValidationUtil.isValidRequired(self.logUserName, Initializer.MIN, Initializer.MAX)):
            isValid = False
        if not (stringValidationUtil.isValidNotRequired(self.logPassword, Initializer.MINPASSWORD, Initializer.MAX)):
            isValid = False
        if not (self.isJdbcDriverValid(self.inventoryJdbcDriver)):
            isValid = False
        if not (stringValidationUtil.isValidRequired(self.inventoryName, Initializer.MIN, Initializer.MAXDB)):
            isValid = False
        if not (stringValidationUtil.isValidRequired(self.inventoryUserName, Initializer.MIN, Initializer.MAX)):
            isValid = False
        if not (stringValidationUtil.isValidNotRequired(self.inventoryPassword, Initializer.MINPASSWORD, Initializer.MAX)):
            isValid = False
        if not (self.isJdbcDriverValid(self.staticPagesJdbcDriver)):
            isValid = False
        if not (stringValidationUtil.isValidRequired(self.staticPagesName, Initializer.MIN, Initializer.MAXDB)):
            isValid = False
        if not (stringValidationUtil.isValidRequired(self.staticPagesUserName, Initializer.MIN, Initializer.MAX)):
            isValid = False
        if not (stringValidationUtil.isValidNotRequired(self.staticPagesPassword, Initializer.MINPASSWORD, Initializer.MAX)):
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
    

    def getJdbcDriverSolutionInfo(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("The following describes the possible problems and solutions regarding the Jdbc Driver error(s):<p/>")
        stringBuffer.append("1. A JDBC driver you specified is not in your classpath.<br/>")
        stringBuffer.append("Solution 1: Move the JDBC driver into any directory specified in the existing classpath. <br/>")
        stringBuffer.append("Solution 2: Add the directory that contains the JDBC driver to the classpath.<br/>")
        stringBuffer.append("Solution 3: Add the JDBC driver to the WEB-INF/lib directory where you installed this webapp.<br/>")
        stringBuffer.append("2. The JDBC driver you specified does not exit.<br/>")
        stringBuffer.append("Solution: Get a JDBC driver. <br/>")
        stringBuffer.append("3. The JDBC driver you specified is not valid.<br/>")
        stringBuffer.append("Solution: Use a valid JDBC driver.<p/>")
        return unicode(stringBuffer)
    

    def getInvalidInfo(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        isJdbcDriversValid = True
        stringBuffer = StringMaker()
        if not (self.isJdbcDriverValid(self.userJdbcDriver)):
            isJdbcDriversValid = False
            stringBuffer.append(self.getJdbcDriverValidationInfo(self.userJdbcDriver))
        stringValidationUtil = StringValidationUtil.getInstance()
        if not (stringValidationUtil.isValidRequired(self.userName, Initializer.MIN, Initializer.MAXDB)):
            stringBuffer.append("User db name should be < " + unicode(Initializer.MAXDB) + " and > " + unicode(Initializer.MIN) + " characters in length.<br />")
        if not (stringValidationUtil.isValidRequired(self.userUserName, Initializer.MIN, Initializer.MAX)):
            stringBuffer.append("User db username should be < " + unicode(Initializer.MAX) + " and > " + unicode(Initializer.MIN) + " characters in length.<br />")
        if not (stringValidationUtil.isValidNotRequired(self.userPassword, Initializer.MINPASSWORD, Initializer.MAX)):
            stringBuffer.append("User DB password should be < " + unicode(Initializer.MAX) + " and > " + unicode(Initializer.MINPASSWORD) + " characters in length.<br />")
        if not (self.isJdbcDriverValid(self.historyJdbcDriver)):
            isJdbcDriversValid = False
            stringBuffer.append(self.getJdbcDriverValidationInfo(self.historyJdbcDriver))
        if not (stringValidationUtil.isValidRequired(self.historyName, Initializer.MIN, Initializer.MAXDB)):
            stringBuffer.append("History db should be < " + unicode(Initializer.MAXDB) + " and > " + unicode(Initializer.MIN) + " characters in length.<br />")
        if not (stringValidationUtil.isValidRequired(self.historyUserName, Initializer.MIN, Initializer.MAX)):
            stringBuffer.append("History db username should be < " + unicode(Initializer.MAX) + " and > " + unicode(Initializer.MIN) + " characters in length.<br />")
        if not (stringValidationUtil.isValidNotRequired(self.historyPassword, Initializer.MINPASSWORD, Initializer.MAX)):
            stringBuffer.append("History db password should be < " + unicode(Initializer.MAX) + " and > " + unicode(Initializer.MINPASSWORD) + " characters in length.<br />")
        if not (self.isJdbcDriverValid(self.logJdbcDriver)):
            isJdbcDriversValid = False
            stringBuffer.append(self.getJdbcDriverValidationInfo(self.logJdbcDriver))
        if not (stringValidationUtil.isValidRequired(self.logName, Initializer.MIN, Initializer.MAXDB)):
            stringBuffer.append("Log db should be < " + unicode(Initializer.MAXDB) + " and > " + unicode(Initializer.MIN) + " characters in length.<br />")
        if not (stringValidationUtil.isValidRequired(self.logUserName, Initializer.MIN, Initializer.MAX)):
            stringBuffer.append("Log db username should be < " + unicode(Initializer.MAX) + " and > " + unicode(Initializer.MIN) + " characters in length.<br />")
        if not (stringValidationUtil.isValidNotRequired(self.logPassword, Initializer.MINPASSWORD, Initializer.MAX)):
            stringBuffer.append("Log db password should be < " + unicode(Initializer.MAX) + " and > " + unicode(Initializer.MINPASSWORD) + " characters in length.<br />")
        if not (self.isJdbcDriverValid(self.inventoryJdbcDriver)):
            isJdbcDriversValid = False
            stringBuffer.append(self.getJdbcDriverValidationInfo(self.inventoryJdbcDriver))
        if not (stringValidationUtil.isValidRequired(self.inventoryName, Initializer.MIN, Initializer.MAXDB)):
            stringBuffer.append("Inventory db should be < " + unicode(Initializer.MAXDB) + " and > " + unicode(Initializer.MIN) + " characters in length.<br />")
        if not (stringValidationUtil.isValidRequired(self.inventoryUserName, Initializer.MIN, Initializer.MAX)):
            stringBuffer.append("Inventory db username should be < " + unicode(Initializer.MAX) + " and > " + unicode(Initializer.MIN) + " characters in length.<br />")
        if not (stringValidationUtil.isValidNotRequired(self.inventoryPassword, Initializer.MINPASSWORD, Initializer.MAX)):
            stringBuffer.append("Inventory DB password should be < " + unicode(Initializer.MAX) + " and > " + unicode(Initializer.MINPASSWORD) + " characters in length.<br />")
        if not (self.isJdbcDriverValid(self.staticPagesJdbcDriver)):
            isJdbcDriversValid = False
            stringBuffer.append(self.getJdbcDriverValidationInfo(self.staticPagesJdbcDriver))
        if not (stringValidationUtil.isValidRequired(self.staticPagesName, Initializer.MIN, Initializer.MAXDB)):
            stringBuffer.append("Static Pages db should be < " + unicode(Initializer.MAXDB) + " and > " + unicode(Initializer.MIN) + " characters in length.<br />")
        if not (stringValidationUtil.isValidRequired(self.staticPagesUserName, Initializer.MIN, Initializer.MAX)):
            stringBuffer.append("Static Pages db username should be < " + unicode(Initializer.MAX) + " and > " + unicode(Initializer.MIN) + " characters in length.<br />")
        if not (stringValidationUtil.isValidNotRequired(self.staticPagesPassword, Initializer.MINPASSWORD, Initializer.MAX)):
            stringBuffer.append("Static Pages DB password should be < " + unicode(Initializer.MAX) + " and > " + unicode(Initializer.MINPASSWORD) + " characters in length.<br />")
        if not (isJdbcDriversValid):
            stringBuffer.append(self.getJdbcDriverSolutionInfo())
        return unicode(stringBuffer)
    

    # throws Exception
    def set(self):
        from ab.org.allbinary.business.init.db.HistoryDbInitInfo import HistoryDbInitInfo
        from ab.org.allbinary.business.init.db.InventoryDbInitInfo import InventoryDbInitInfo
        from ab.org.allbinary.business.init.db.LogDbInitInfo import LogDbInitInfo
        from ab.org.allbinary.business.init.db.StaticPagesDbInitInfo import StaticPagesDbInitInfo
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        self.logUtil.putF("Creating DB connection files", self, "set()")
        userDbInitInfo = UserDbInitInfo(False)
        userDbInitInfo.setJdbcDriver(self.userJdbcDriver)
        userDbInitInfo.setName(self.userName)
        userDbInitInfo.setUserName(self.userUserName)
        userDbInitInfo.setPassword(self.userPassword)
        userDbInitInfo.setSchema(self.userSchema)
        userDbInitInfo.setServer(self.userServer)
        userDbInitInfo.setPort(self.userPort)
        userDbInitInfo.setHasRead(True)
        userDbInitInfo.write()
        historyDbInitInfo = HistoryDbInitInfo(False)
        historyDbInitInfo.setJdbcDriver(self.historyJdbcDriver)
        historyDbInitInfo.setName(self.historyName)
        historyDbInitInfo.setUserName(self.historyUserName)
        historyDbInitInfo.setPassword(self.historyPassword)
        historyDbInitInfo.setSchema(self.historySchema)
        historyDbInitInfo.setServer(self.historyServer)
        historyDbInitInfo.setPort(self.historyPort)
        historyDbInitInfo.setHasRead(True)
        historyDbInitInfo.write()
        logDbInitInfo = LogDbInitInfo(False)
        logDbInitInfo.setJdbcDriver(self.logJdbcDriver)
        logDbInitInfo.setName(self.logName)
        logDbInitInfo.setUserName(self.logUserName)
        logDbInitInfo.setPassword(self.logPassword)
        logDbInitInfo.setSchema(self.logSchema)
        logDbInitInfo.setServer(self.logServer)
        logDbInitInfo.setPort(self.logPort)
        logDbInitInfo.setHasRead(True)
        logDbInitInfo.write()
        staticPagesDbInitInfo = StaticPagesDbInitInfo(False)
        staticPagesDbInitInfo.setJdbcDriver(self.staticPagesJdbcDriver)
        staticPagesDbInitInfo.setName(self.staticPagesName)
        staticPagesDbInitInfo.setUserName(self.staticPagesUserName)
        staticPagesDbInitInfo.setPassword(self.staticPagesPassword)
        staticPagesDbInitInfo.setSchema(self.staticPagesSchema)
        staticPagesDbInitInfo.setServer(self.staticPagesServer)
        staticPagesDbInitInfo.setPort(self.staticPagesPort)
        staticPagesDbInitInfo.setHasRead(True)
        staticPagesDbInitInfo.write()
        inventoryDbInitInfo = InventoryDbInitInfo(False)
        inventoryDbInitInfo.setJdbcDriver(self.inventoryJdbcDriver)
        inventoryDbInitInfo.setName(self.inventoryName)
        inventoryDbInitInfo.setUserName(self.inventoryUserName)
        inventoryDbInitInfo.setPassword(self.inventoryPassword)
        inventoryDbInitInfo.setSchema(self.inventorySchema)
        inventoryDbInitInfo.setServer(self.inventoryServer)
        inventoryDbInitInfo.setPort(self.inventoryPort)
        inventoryDbInitInfo.setHasRead(True)
        inventoryDbInitInfo.write()
        self.logUtil.putF("Created DB connection files", self, "set()")
# from java.util.HashMap import HashMap
# from java.util.Map import Map
# from java.util.Set import Set
# from org.allbinary.business.init.db.HistoryDbInitInfo import HistoryDbInitInfo
# from org.allbinary.business.init.db.InventoryDbInitInfo import InventoryDbInitInfo
# from org.allbinary.business.init.db.LogDbInitInfo import LogDbInitInfo
# from org.allbinary.business.init.db.StaticPagesDbInitInfo import StaticPagesDbInitInfo
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


