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
# package org.allbinary.logic.communication.sql

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.communication.sql.AbSqlRow import AbSqlRow


@java_inherited_overloads
class AbSqlBean(AbSqlRow):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("METHOD_GET_FIELD", None)
        vars(self).setdefault("METHOD_IS_SUBSET_OF_ENTRY", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.METHOD_GET_FIELD = "getField"
        self.METHOD_IS_SUBSET_OF_ENTRY = "isSubsetOfEntry"
    

    @java_hints(databaseConnectionInfoInterface="DbConnectionInfo")
    def __init__(self, databaseConnectionInfoInterface):
        AbSqlBean._java_defaults(self)
        from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        super(AbSqlBean, self).__init__(databaseConnectionInfoInterface)
        AbSqlBean._init_fields(self)
    

    @java_hints(key="str", value="str", requestedField="str")
    def getField_j3(self, key, value, requestedField):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT)
        stringBuffer.append(requestedField)
        stringBuffer.append(self.sqlStrings.FROM)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.WHERE)
        stringBuffer.append(key)
        stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
        stringBuffer.append(value)
        stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
        sqlStatement = unicode(stringBuffer)
        try:
            field = self.stringUtil.EMPTY_STRING
            rset = self.executeSQLStatement(sqlStatement)
            while rset.next():
                field = rset.getString(requestedField)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    stringBuffer.delete(0, stringBuffer.length())
                    stringBuffer.append(self.sqlStrings.SQL_STATEMENT_LABEL)
                    stringBuffer.append(sqlStatement)
                    stringBuffer.append(self.sqlStrings.FIELD_VALUE)
                    stringBuffer.append(field)
                    self.logUtil.putF(unicode(stringBuffer), self, self.METHOD_GET_FIELD)
                return field
            return None
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self, self.METHOD_GET_FIELD, e)
            return (self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null")
    

    @java_hints(keysAndValues="HashMap", requestedField="str")
    def getField_j2(self, keysAndValues, requestedField):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT)
        stringBuffer.append(requestedField)
        stringBuffer.append(self.sqlStrings.FROM)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.WHERE)
        try:
            field = self.stringUtil.EMPTY_STRING
            set = keysAndValues.keySet()
            keyArray = set.toArray()
            size = len(keyArray)
            key = None
            value = None
            for i in range(0, size):
                key = keyArray[i]
                value = java_new_string(keysAndValues.get(key))
                stringBuffer.append(key)
                stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
                stringBuffer.append(value)
                stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
                if i < (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                    stringBuffer.append(self.sqlStrings.AND)
            sqlStatement = unicode(stringBuffer)
            rset = self.executeSQLStatement(sqlStatement)
            while rset.next():
                field = rset.getString(requestedField)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    stringBuffer.delete(0, stringBuffer.length())
                    stringBuffer.append(self.sqlStrings.SQL_STATEMENT_LABEL)
                    stringBuffer.append(sqlStatement)
                    stringBuffer.append(self.sqlStrings.FIELD_VALUE)
                    stringBuffer.append(field)
                    self.logUtil.putF(unicode(stringBuffer), self, self.METHOD_GET_FIELD)
                return field
            return None
        except Exception as e:
            sqlStatement = unicode(stringBuffer)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self, self.METHOD_GET_FIELD, e)
            return (self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null")

    def getField(self, *args):
        implementation = AbSqlBean.__dict__.get("getField_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbSqlBean)(*args)
        return super(AbSqlBean, self).getField(*args)
    

    @java_hints(key="str", value="str", columnsAndValues="HashMap")
    def isSubsetOfEntry(self, key, value, columnsAndValues):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT)
        try:
            keyArray = columnsAndValues.keySet().toArray()
            size = len(keyArray)
            stringBuffer.append(self.commonSeps.SPACE)
            stringBuffer.append(key)
            for i in range(0, size):
                stringBuffer.append(self.commonSeps.SPACE)
                stringBuffer.append(unicode(keyArray[i]))
            stringBuffer.append(self.sqlStrings.FROM)
            stringBuffer.append(self.getTableName())
            stringBuffer.append(self.sqlStrings.WHERE)
            stringBuffer.append(key)
            stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
            stringBuffer.append(value)
            stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
            sqlStatement = unicode(stringBuffer)
            rset = self.executeSQLStatement(sqlStatement)
            columnName = None
            field = None
            while rset.next():
                keyArray2 = columnsAndValues.keySet().toArray()
                size2 = len(keyArray2)
                for i in range(0, size2):
                    columnName = unicode(keyArray2[i])
                    field = unicode(rset.getObject(columnName))
                    if java_compare_to(field, columnsAndValues.get(columnName)) != 0:
                        return GLOBALS2.NOTASUBSET
            if rset.getRow() != 1:
                return GLOBALS2.NOTASUBSET
            else:
                return GLOBALS2.ISASUBSET
        except Exception as e:
            sqlStatement = unicode(stringBuffer)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self, self.METHOD_IS_SUBSET_OF_ENTRY, e)
            return (self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null")
# from java.sql.ResultSet import ResultSet
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


