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
# package org.allbinary.data.tables.user.commerce.inventory.item.options

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.user.commerce.inventory.item.options.BasicOptionItemsEntityInterface import BasicOptionItemsEntityInterface


@java_inherited_overloads
class BasicOptionItemsEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, BasicOptionItemsEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicItemData", None)
        vars(self).setdefault("tableName", None)

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        self.tableName = "basicoptionitems"
    

    def __init__(self):
        BasicOptionItemsEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.InventoryDbInitInfo import InventoryDbInitInfo
        super(BasicOptionItemsEntity, self).__init__(InventoryDbInitInfo())
        BasicOptionItemsEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(BasicOptionItemsEntity, self), "insert", values)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.INSERT)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.INSERT, e)
    

    @java_hints(value="str")
    def delete(self, value):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(BasicOptionItemsEntity, self), "deleteWhere", self.basicItemData.ID, value)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.commonStrings.delete)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.delete, e)
    

    def createTableStatement(self):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.inventory.item.option.BasicOptionItemData import BasicOptionItemData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE).append(self.tableName).append(self.sqlStrings.START).append(self.basicItemData.ID).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(BasicOptionItemData.OPTION_ONE_TITLE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(BasicOptionItemData.DEFAULT_OPTION_ITEM).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(BasicOptionItemData.DEFAULT_OPTION_VALUE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(BasicOptionItemData.OPTION_ONE_ONE_ITEM).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_ONE_VALUE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_TWO_ITEM).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_TWO_VALUE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_THREE_ITEM).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_THREE_VALUE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_FOUR_ITEM).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_FOUR_VALUE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_FIVE_ITEM).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_FIVE_VALUE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_SIX_ITEM).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_SIX_VALUE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_SEVEN_ITEM).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_SEVEN_VALUE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_EIGHT_ITEM).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_EIGHT_VALUE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_NINE_ITEM).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(BasicOptionItemData.OPTION_ONE_NINE_VALUE).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(EntryData.getInstance().TIMECREATED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(EntryData.getInstance().LASTMODIFIED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(self.sqlStrings.PRIMARY_KEY).append(self.basicItemData.ID).append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        return java_super_call(super(BasicOptionItemsEntity, self), "createTable", self.createTableStatement())
    

    @java_hints(updatedValues="HashMap")
    def update(self, updatedValues):
        from ab.java.util.HashMap import HashMap
        java_super_call(super(BasicOptionItemsEntity, self), "updateWhere", self.basicItemData.ID, updatedValues.get(self.basicItemData.ID), updatedValues)
    

    def dropTable(self):
        return java_super_call(super(BasicOptionItemsEntity, self), "dropTable")
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.InventoryDbInitInfo import InventoryDbInitInfo
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.business.user.commerce.inventory.item.option.BasicOptionItemData import BasicOptionItemData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


