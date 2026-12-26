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
# package org.allbinary.data.tables.user.address

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.user.address.StreetAddressesEntityInterface import StreetAddressesEntityInterface


@java_inherited_overloads
class StreetAddressesEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, StreetAddressesEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("userName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "userName" not in vars(self): self.userName = None

    def __init__(self, *args):
        if len(args) == 0:
            StreetAddressesEntity._constructor0(self, *args)
        elif len(args) == 1:
            StreetAddressesEntity._constructor1(self, *args)
    

    def _constructor0(self):
        StreetAddressesEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        super(StreetAddressesEntity, self).__init__(UserDbInitInfo())
        StreetAddressesEntity._init_fields(self)
    

    @java_hints(userName="str")
    def _constructor1(self, userName):
        StreetAddressesEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        super(StreetAddressesEntity, self).__init__(UserDbInitInfo())
        StreetAddressesEntity._init_fields(self)
        self.userName = userName
    

    @java_hints(index="int")
    def remove(self, index):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            whereHashMap = StdUtil.getInstance().createHashMap()
            whereHashMap.put(UserData.USERNAME, self.userName)
            whereHashMap.put(StreetAddressData.ID, unicode(index))
            java_super_call(super(StreetAddressesEntity, self), "deleteWhere", whereHashMap)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "remove")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "remove", e)
    

    @java_hints(address="StreetAddress")
    def add_j1(self, address):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.data.tables.TableDataFactory import TableDataFactory
        self.add(address, TableDataFactory.getInstance().INTEGER_MAX_VALUE_STRING)
    

    @java_hints(address="StreetAddress", index="str")
    def add_j2(self, address, index):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            values = BasicArrayListD()
            values.add(index)
            values.add(self.userName)
            values.add(StringUtil.getInstance().EMPTY_STRING)
            values.add(address.getName())
            values.add(address.getStreet())
            values.add(address.getCity())
            values.add(address.getState())
            values.add(address.getCode())
            values.add(address.getCountry())
            calendar = Calendar.getInstance()
            time = java_new_string(unicode(int(calendar.getTimeInMillis())))
            values.add(time)
            java_super_call(super(StreetAddressesEntity, self), "insert", values)
            self.setDefault(self.getLastId())
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "add")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "add", e)

    def add(self, *args):
        implementation = StreetAddressesEntity.__dict__.get("add_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, StreetAddressesEntity)(*args)
        return super(StreetAddressesEntity, self).add(*args)
    

    @java_hints(address="StreetAddress")
    def update(self, address):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            addressHashMap = address.toHashMap()
            whereKeyValuePairs = StdUtil.getInstance().createHashMap()
            whereKeyValuePairs.put(StreetAddressData.ID, address.getId())
            whereKeyValuePairs.put(UserData.USERNAME, self.userName)
            java_super_call(super(StreetAddressesEntity, self), "updateWhere", whereKeyValuePairs, addressHashMap)
            self.setDefault(address.getId())
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "update")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "add", e)
    

    def getLastId(self):
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        return java_super_call(super(StreetAddressesEntity, self), "getLargestIntegerInColumnWhere", StreetAddressData.ID, UserData.USERNAME, self.userName)
    

    def get_j0(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            streetAddressVector = BasicArrayListD()
            keyAndValue = StdUtil.getInstance().createHashMap()
            keyAndValue.put(UserData.USERNAME, self.userName)
            addressList = java_super_call(super(StreetAddressesEntity, self), "getRows", keyAndValue)
            size = addressList.size()
            for index in range(0, size):
                addressHashMap = addressList.get(index)
                streetAddress = StreetAddress(addressHashMap)
                if streetAddress is not None:
                    streetAddressVector.add(streetAddress)
            return streetAddressVector
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.GET, e)
            return None
    

    @java_hints(index="int")
    def get_j1(self, index):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            keyAndValue = StdUtil.getInstance().createHashMap()
            keyAndValue.put(UserData.USERNAME, self.userName)
            keyAndValue.put(StreetAddressData.ID, unicode(index))
            addressHashMap = java_super_call(super(StreetAddressesEntity, self), "getRow", keyAndValue)
            if addressHashMap is not None:
                return StreetAddress(addressHashMap)
            else:
                return None
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.GET, e)
            return None

    def get(self, *args):
        implementation = StreetAddressesEntity.__dict__.get("get_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, StreetAddressesEntity)(*args)
        return super(StreetAddressesEntity, self).get(*args)
    

    def getDefault(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            addressHashMap = StdUtil.getInstance().createHashMap()
            updateKeyAndValue = StdUtil.getInstance().createHashMap()
            updateKeyAndValue.put(StreetAddressData.DEFAULT, StreetAddressData.DEFAULT)
            updateKeyAndValue.put(UserData.USERNAME, self.userName)
            addressHashMap = java_super_call(super(StreetAddressesEntity, self), "getRow", updateKeyAndValue)
            if addressHashMap is not None:
                streetAddress = StreetAddress(addressHashMap)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF(self.commonStrings.SUCCESS, self, "getDefault")
                return streetAddress
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF("No Default Address Found", self, "getDefault")
                return None
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "getDefault", e)
            return None
    

    @java_hints(value="str")
    def setDefault(self, value):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            updateKeyAndValue = StdUtil.getInstance().createHashMap()
            whereKeyAndValue = StdUtil.getInstance().createHashMap()
            whereKeyAndValue.put(UserData.USERNAME, self.userName)
            streetAddress = self.getDefault()
            if streetAddress is not None:
                updateKeyAndValue.put(StreetAddressData.DEFAULT, StringUtil.getInstance().EMPTY_STRING)
                whereKeyAndValue.put(StreetAddressData.ID, streetAddress.getId())
                java_super_call(super(StreetAddressesEntity, self), "updateWhere", whereKeyAndValue, updateKeyAndValue)
            whereKeyAndValue.put(StreetAddressData.ID, value)
            updateKeyAndValue.put(StreetAddressData.DEFAULT, StreetAddressData.DEFAULT)
            java_super_call(super(StreetAddressesEntity, self), "updateWhere", whereKeyAndValue, updateKeyAndValue)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "setDefault")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "setShippingAddress", e)
    

    def getUserName(self):
        return self.userName
    

    def createTableStatement(self):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE).append(self.getTableName()).append(self.sqlStrings.START).append(StreetAddressData.ID).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_AUTO_INCREMENT_NOT_NULL).append(UserData.USERNAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(StreetAddressData.DEFAULT).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(StreetAddressData.NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(StreetAddressData.STREET).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(StreetAddressData.CITY).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(StreetAddressData.STATE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(StreetAddressData.CODE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(StreetAddressData.COUNTRY).append(self.sqlTypeStrings.MAX_CHAR_COLUMN).append(EntryData.getInstance().TIMECREATED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(self.sqlStrings.PRIMARY_KEY).append(StreetAddressData.ID).append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        return java_super_call(super(StreetAddressesEntity, self), "createTable", self.createTableStatement())
    

    def drop(self):
        return java_super_call(super(StreetAddressesEntity, self), "dropTable")
    

    def dropTable(self):
        return java_super_call(super(StreetAddressesEntity, self), "dropTable")
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.address.StreetAddress import StreetAddress
# from org.allbinary.business.user.address.StreetAddressData import StreetAddressData
# from org.allbinary.data.tables.TableDataFactory import TableDataFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


