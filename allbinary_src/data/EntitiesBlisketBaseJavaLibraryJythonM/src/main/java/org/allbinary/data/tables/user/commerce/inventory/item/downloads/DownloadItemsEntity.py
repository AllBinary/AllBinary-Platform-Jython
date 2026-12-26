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
# package org.allbinary.data.tables.user.commerce.inventory.item.downloads

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.user.commerce.inventory.item.downloads.DownloadItemsEntityInterface import DownloadItemsEntityInterface


@java_inherited_overloads
class DownloadItemsEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, DownloadItemsEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicItemData", None)
        vars(self).setdefault("tableName", None)

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        self.tableName = "downloaditems"
    

    def __init__(self):
        DownloadItemsEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.InventoryDbInitInfo import InventoryDbInitInfo
        super(DownloadItemsEntity, self).__init__(InventoryDbInitInfo())
        DownloadItemsEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(DownloadItemsEntity, self), "insert", values)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.INSERT)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.INSERT, e)
    

    @java_hints(value="str")
    def delete(self, value):
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(DownloadItemsEntity, self), "deleteWhere", DownloadItemData.ID, value)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.commonStrings.delete)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.delete, e)
    

    @java_hints(updatedValues="HashMap")
    def update(self, updatedValues):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        java_super_call(super(DownloadItemsEntity, self), "updateWhere", DownloadItemData.ID, updatedValues.get(DownloadItemData.ID), updatedValues)
    

    @java_hints(id="str")
    def getForItem_j1(self, id):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadableItem import DownloadableItem
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        returnVector = BasicArrayListD()
        keysAndValues = StdUtil.getInstance().createHashMap()
        keysAndValues.put(self.basicItemData.ID, id)
        vector = java_super_call(super(DownloadItemsEntity, self), "getRows", keysAndValues)
        size = vector.size()
        for index in range(0, size):
            hashMap = vector.get(index)
            returnVector.add(DownloadableItem(hashMap))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
            self.logUtil.putF("Found: " + unicode(size), self, "getForItem")
        return returnVector
    

    @java_hints(id="str", downloadItemId="str")
    def getForItem_j2(self, id, downloadItemId):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadableItem import DownloadableItem
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        returnVector = BasicArrayListD()
        keysAndValues = StdUtil.getInstance().createHashMap()
        keysAndValues.put(self.basicItemData.ID, id)
        keysAndValues.put(DownloadItemData.ID, downloadItemId)
        vector = java_super_call(super(DownloadItemsEntity, self), "getRows", keysAndValues)
        size = vector.size()
        for index in range(0, size):
            hashMap = vector.get(index)
            returnVector.add(DownloadableItem(hashMap))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
            self.logUtil.putF("Found: " + unicode(size), self, "getForItem")
        return returnVector

    def getForItem(self, *args):
        implementation = DownloadItemsEntity.__dict__.get("getForItem_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, DownloadItemsEntity)(*args)
        return super(DownloadItemsEntity, self).getForItem(*args)
    

    def createTableStatement(self):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE).append(self.tableName).append(self.sqlStrings.START).append(DownloadItemData.ID).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(self.basicItemData.ID).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(EntryData.getInstance().ENABLE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(DownloadItemData.SPECIAL_NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(DownloadItemData.VERSION).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(DownloadItemData.CHANGES).append(self.sqlTypeStrings.BLOB_NOT_NULL).append(DownloadItemData.SYSTEM).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(DownloadItemData.PLATFORM).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(DownloadItemData.LICENSE_FILE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(DownloadItemData.FILE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(DownloadItemData.SIZE).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(DownloadItemData.VALID_TIME).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(DownloadItemData.RETRIES).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(EntryData.getInstance().TIMECREATED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(EntryData.getInstance().LASTMODIFIED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(self.sqlStrings.PRIMARY_KEY).append(DownloadItemData.ID).append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        return java_super_call(super(DownloadItemsEntity, self), "createTable", self.createTableStatement())
    

    def dropTable(self):
        return java_super_call(super(DownloadItemsEntity, self), "dropTable")
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.InventoryDbInitInfo import InventoryDbInitInfo
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
# from org.allbinary.business.user.commerce.inventory.item.download.DownloadableItem import DownloadableItem
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


