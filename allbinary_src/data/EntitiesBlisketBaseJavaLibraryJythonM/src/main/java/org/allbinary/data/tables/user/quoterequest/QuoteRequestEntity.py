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
# package org.allbinary.data.tables.user.quoterequest

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.user.quoterequest.QuoteRequestEntityInterface import QuoteRequestEntityInterface


@java_inherited_overloads
class QuoteRequestEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, QuoteRequestEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("tableName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tableName = "quoterequest"
    

    def __init__(self):
        QuoteRequestEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        super(QuoteRequestEntity, self).__init__(UserDbInitInfo())
        QuoteRequestEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(QuoteRequestEntity, self), "insert", values)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.INSERT)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.INSERT, e)
    

    # throws Exception
    @java_hints(userName="str", id="int")
    def get(self, userName, id):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.quoterequest.QuoteRequestData import QuoteRequestData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.quoterequest.QuoteRequest import QuoteRequest
        from ab.org.allbinary.logic.StdUtil import StdUtil
        row = StdUtil.getInstance().createHashMap()
        row.put(UserData.USERNAME, userName)
        row.put(QuoteRequestData.getInstance().ID, java_str(id))
        quoteRequestHashMap = java_super_call(super(QuoteRequestEntity, self), "getRow", row)
        if quoteRequestHashMap is not None:
            return QuoteRequest(quoteRequestHashMap)
        else:
            return None
    

    @java_hints(userName="str")
    def getIds(self, userName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.quoterequest.QuoteRequestData import QuoteRequestData
        from ab.org.allbinary.business.user.UserData import UserData
        return java_super_call(super(QuoteRequestEntity, self), "getColumnWhere", QuoteRequestData.getInstance().ID, UserData.USERNAME, userName)
    

    @java_hints(key="str", value="str")
    def deleteWhere(self, key, value):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(QuoteRequestEntity, self), "deleteWhere", key, value)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "deleteWhere")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "deleteWhere", e)
    

    def createTableStatement(self):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.quoterequest.QuoteRequestData import QuoteRequestData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        quoteRequestData = QuoteRequestData.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE).append(self.tableName).append(self.sqlStrings.START)
        stringBuffer.append(quoteRequestData.ID).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(UserData.USERNAME)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(quoteRequestData.PROJECT_INFO)
        stringBuffer.append(self.sqlTypeStrings.BLOB_NOT_NULL)
        stringBuffer.append(quoteRequestData.CUSTOMER_COMMENTS)
        stringBuffer.append(self.sqlTypeStrings.BLOB_NOT_NULL)
        stringBuffer.append(quoteRequestData.BUDGET)
        stringBuffer.append(self.sqlTypeStrings.BLOB_NOT_NULL)
        stringBuffer.append(quoteRequestData.TIMEFRAME)
        stringBuffer.append(self.sqlTypeStrings.BLOB_NOT_NULL)
        stringBuffer.append(quoteRequestData.COMMENTS)
        stringBuffer.append(self.sqlTypeStrings.BLOB_NOT_NULL)
        stringBuffer.append(EntryData.getInstance().TIMECREATED)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(EntryData.getInstance().LASTMODIFIED)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(self.sqlStrings.PRIMARY_KEY)
        stringBuffer.append(quoteRequestData.ID)
        stringBuffer.append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        return java_super_call(super(QuoteRequestEntity, self), "createTable", self.createTableStatement())
    

    def dropTable(self):
        result = java_new_string(java_super_call(super(QuoteRequestEntity, self), "dropTable"))
        return result
    

    @java_hints(userName="str", updatedValues="HashMap")
    def update(self, userName, updatedValues):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserData import UserData
        java_super_call(super(QuoteRequestEntity, self), "updateWhere", UserData.USERNAME, userName, updatedValues)
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.business.quoterequest.QuoteRequestData import QuoteRequestData
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.quoterequest.QuoteRequest import QuoteRequest
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


