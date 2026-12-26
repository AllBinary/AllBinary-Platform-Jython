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
# package org.allbinary.data.tables.advertisement

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.advertisement.AdvertisementsEntityInterface import AdvertisementsEntityInterface


@java_inherited_overloads
class AdvertisementsEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, AdvertisementsEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("tableName", None)
        vars(self).setdefault("_INDEX", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tableName = "advertisements"
        self._INDEX = "_index"
    

    def __init__(self):
        AdvertisementsEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        super(AdvertisementsEntity, self).__init__(UserDbInitInfo())
        AdvertisementsEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    @java_hints(value="str")
    def delete(self, value):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(AdvertisementsEntity, self), "deleteWhere", EntryData.getInstance().ID, value)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.commonStrings.delete)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.delete, e)
    

    @java_hints(storeName="str")
    def get_j1(self, storeName):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        keysAndValues = StdUtil.getInstance().createHashMap()
        keysAndValues.put(StoreFrontData.getInstance().NAME, storeName)
        hashMapVector = java_super_call(super(AdvertisementsEntity, self), "getRows", keysAndValues)
        vector = BasicArrayListD()
        size = hashMapVector.size()
        for index in range(0, size):
            hashMap = hashMapVector.get(index)
        return vector
    

    @java_hints(storeName="str", advertismentName="str")
    def get_j2(self, storeName, advertismentName):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.advertisement.AdvertisementData import AdvertisementData
        from ab.org.allbinary.business.advertisement.AdvertisementInterface import AdvertisementInterface
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        keysAndValues = StdUtil.getInstance().createHashMap()
        keysAndValues.put(StoreFrontData.getInstance().NAME, storeName)
        keysAndValues.put(AdvertisementData.getInstance().NAME, advertismentName)
        hashMap = java_super_call(super(AdvertisementsEntity, self), "getRow", keysAndValues)
        return None

    def get(self, *args):
        implementation = AdvertisementsEntity.__dict__.get("get_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AdvertisementsEntity)(*args)
        return super(AdvertisementsEntity, self).get(*args)
    

    def createTableStatement(self):
        from ab.org.allbinary.business.DynamicObjectData import DynamicObjectData
        from ab.org.allbinary.business.advertisement.AdvertisementData import AdvertisementData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        advertisementData = AdvertisementData.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE)
        stringBuffer.append(self.getTableName()).append(self.sqlStrings.START).append(advertisementData.NAME).append(self._INDEX).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(advertisementData.NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(StoreFrontData.getInstance().NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(advertisementData.DESCRIPTION).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(DynamicObjectData.NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(EntryData.getInstance().TIMECREATED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(EntryData.getInstance().LASTMODIFIED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(self.sqlStrings.PRIMARY_KEY).append(advertisementData.NAME).append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        returnStr = java_super_call(super(AdvertisementsEntity, self), "createTable", self.createTableStatement())
        return returnStr
    

    @java_hints(updatedValues="HashMap")
    def update(self, updatedValues):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        java_super_call(super(AdvertisementsEntity, self), "updateWhere", EntryData.getInstance().ID, updatedValues.get(EntryData.getInstance().ID), updatedValues)
    

    def dropTable(self):
        return java_super_call(super(AdvertisementsEntity, self), "dropTable")
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        java_super_call(super(AdvertisementsEntity, self), "insert", values)
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.DynamicObjectData import DynamicObjectData
# from org.allbinary.business.advertisement.AdvertisementData import AdvertisementData
# from org.allbinary.business.advertisement.AdvertisementInterface import AdvertisementInterface
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


