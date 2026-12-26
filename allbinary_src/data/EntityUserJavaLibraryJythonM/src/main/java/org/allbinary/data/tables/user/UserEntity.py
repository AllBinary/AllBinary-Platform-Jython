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
# package org.allbinary.data.tables.user

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.user.UserEntityInterface import UserEntityInterface


@java_inherited_overloads
class UserEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, UserEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("tableName", None)
        vars(self).setdefault("COMMAND_SUCCESS_FOR_USER", None)
        vars(self).setdefault("PASSWORD_LABEL", None)
        vars(self).setdefault("EQUALS", None)
        vars(self).setdefault("COMMAND_SUCCESS_BUT_LOGIN_FAILED", None)
        vars(self).setdefault("INVALID_PASSWORD_LABEL", None)
        vars(self).setdefault("NOT_EQUAL", None)
        vars(self).setdefault("END_QUOTES", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.logUtil = LogUtil.getInstance()
        self.tableName = "user"
        self.COMMAND_SUCCESS_FOR_USER = "Command Success for user: "
        self.PASSWORD_LABEL = " Password: "
        self.EQUALS = "=="
        self.COMMAND_SUCCESS_BUT_LOGIN_FAILED = "Command Success but login failed for user: "
        self.INVALID_PASSWORD_LABEL = " Password: \n\""
        self.NOT_EQUAL = "\"!=\""
        self.END_QUOTES = CommonSeps.getInstance().QUOTE
    

    def __init__(self):
        UserEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        super(UserEntity, self).__init__(UserDbInitInfo())
        UserEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(UserEntity, self), "insert", values)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.INSERT)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.INSERT, e)
    

    # throws Exception
    def getAdministrators(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
        return self.getUsersWithRole(UserRoleFactory.getInstance().ADMINISTRATOR)
    

    # throws Exception
    @java_hints(storeFrontInterface="StoreFrontInterface")
    def getStoreManagers(self, storeFrontInterface):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.modules.User import User
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        from ab.org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
        from ab.org.allbinary.logic.StdUtil import StdUtil
        keysAndValues = StdUtil.getInstance().createHashMap()
        usersVector = BasicArrayListD()
        keysAndValues.put(UserRoleData.NAME, unicode(UserRoleFactory.getInstance().STOREMANAGER))
        keysAndValues.put(UserData.PERMISSIONS, storeFrontInterface.getName())
        usersHashMapVector = java_super_call(super(UserEntity, self), "getRows", keysAndValues)
        size = usersHashMapVector.size()
        for i in range(0, size):
            userHashMap = usersHashMapVector.get(i)
            if userHashMap is not None:
                usersVector.add(User(userHashMap))
        return usersVector
    

    # throws Exception
    def getCustomers(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
        return self.getUsersWithRole(UserRoleFactory.getInstance().CUSTOMER)
    

    # throws Exception
    @java_hints(userRole="UserRole")
    def getUsersWithRole(self, userRole):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.modules.User import User
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        keysAndValues = StdUtil.getInstance().createHashMap()
        usersVector = BasicArrayListD()
        keysAndValues.put(UserRoleData.NAME, unicode(userRole))
        usersHashMapVector = java_super_call(super(UserEntity, self), "getRows", keysAndValues)
        size = usersHashMapVector.size()
        for index in range(0, size):
            userHashMap = usersHashMapVector.get(index)
            if userHashMap is not None:
                usersVector.add(User(userHashMap))
        return usersVector
    

    # throws Exception
    @java_hints(storeFrontInterface="StoreFrontInterface")
    def getUsers(self, storeFrontInterface):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.modules.User import User
        from ab.org.allbinary.logic.StdUtil import StdUtil
        keysAndValues = StdUtil.getInstance().createHashMap()
        usersVector = BasicArrayListD()
        keysAndValues.put(StoreFrontData.getInstance().NAME, storeFrontInterface.getName())
        usersHashMapVector = java_super_call(super(UserEntity, self), "getRows", keysAndValues)
        size = usersHashMapVector.size()
        for index in range(0, size):
            userHashMap = usersHashMapVector.get(index)
            if userHashMap is not None:
                usersVector.add(User(userHashMap))
        return usersVector
    

    # throws Exception
    @java_hints(userName="str")
    def getUser(self, userName):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.CreateUserFactory import CreateUserFactory
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        from ab.org.allbinary.logic.StdUtil import StdUtil
        row = StdUtil.getInstance().createHashMap()
        row.put(UserData.USERNAME, userName)
        userHashMap = java_super_call(super(UserEntity, self), "getRow", row)
        if userHashMap is not None:
            return CreateUserFactory.getInstance(userHashMap)
        else:
            return None
    

    @java_hints(key="str", value="str")
    def deleteWhere(self, key, value):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(UserEntity, self), "deleteWhere", key, value)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "deleteWhere")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "deleteWhere", e)
    

    @java_hints(userName="str", password="str")
    def login(self, userName, password):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.control.crypt.SuperCrypt import SuperCrypt
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            isUserNameAndPasswordCorrect = 0
            result = java_super_call(super(UserEntity, self), "getField", UserData.USERNAME, userName, UserData.PASSWORD)
            encryption = java_super_call(super(UserEntity, self), "getField", UserData.USERNAME, userName, EntryData.getInstance().ENCRYPTION)
            if encryption is not None and java_compare_to(encryption, self.stringUtil.EMPTY_STRING) != 0:
                isUserNameAndPasswordCorrect = java_compare_to(result, SuperCrypt(int(int(encryption))).encrypt(password))
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF("Command Success but login failed for user: " + (userName if userName is not None else "null") + " because user did not exist", self, "login")
                return GLOBALS2.LOGINFAILED
            if isUserNameAndPasswordCorrect == 0:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    stringBuffer = StringMaker()
                    stringBuffer.append(self.COMMAND_SUCCESS_FOR_USER)
                    stringBuffer.append(userName)
                    stringBuffer.append(self.PASSWORD_LABEL)
                    stringBuffer.append(password)
                    stringBuffer.append(self.EQUALS)
                    stringBuffer.append(result)
                    self.logUtil.putF(unicode(stringBuffer), self, "login")
                return GLOBALS2.LOGINSUCCESS
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    stringBuffer = StringMaker()
                    stringBuffer.append(self.COMMAND_SUCCESS_BUT_LOGIN_FAILED)
                    stringBuffer.append(userName)
                    stringBuffer.append(self.INVALID_PASSWORD_LABEL)
                    stringBuffer.append(SuperCrypt(int(int(encryption))).encrypt(password))
                    stringBuffer.append(self.NOT_EQUAL)
                    stringBuffer.append(result)
                    stringBuffer.append(self.END_QUOTES)
                    self.logUtil.putF(unicode(stringBuffer), self, "login")
                return GLOBALS2.LOGINFAILED
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "login", e)
            return "Error"
    

    @java_hints(userName="str", updatedValues="HashMap")
    def update(self, userName, updatedValues):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserData import UserData
        java_super_call(super(UserEntity, self), "updateWhere", UserData.USERNAME, userName, updatedValues)
    

    def dropTables(self):
        return java_super_call(super(UserEntity, self), "dropTable")
    

    def createTableStatement(self):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.role.UserRoleData import UserRoleData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        entryData = EntryData.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE).append(self.tableName).append(self.sqlStrings.START).append(UserData.USERNAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(UserData.PREFIXNAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.FIRSTNAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.LASTNAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.MIDDLENAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.SUFFIXNAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.COMPANY).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.POSITIONATCOMPANY).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.MAINEMAIL).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(UserData.SECONDARYEMAIL).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.HOMEPHONE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.CELLPHONE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.WORKPHONE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.OTHERCONTACT).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.ELECTRONICDEVICE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.FAX).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserRoleData.NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(UserData.CONFIGURATION).append(self.sqlTypeStrings.BLOB_NOT_NULL).append(UserData.PERMISSIONS).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(entryData.ENCRYPTION).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(UserData.SECRET).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(UserData.PASSWORD).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(entryData.ENABLE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(entryData.TIMECREATED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(entryData.LASTMODIFIED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(self.sqlStrings.PRIMARY_KEY).append(UserData.USERNAME).append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        return java_super_call(super(UserEntity, self), "createTable", self.createTableStatement())
    

    def dropTable(self):
        return java_super_call(super(UserEntity, self), "dropTable")
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.business.user.CreateUserFactory import CreateUserFactory
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.UserInterface import UserInterface
# from org.allbinary.business.user.modules.User import User
# from org.allbinary.business.user.role.UserRole import UserRole
# from org.allbinary.business.user.role.UserRoleData import UserRoleData
# from org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.SuperCrypt import SuperCrypt
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


