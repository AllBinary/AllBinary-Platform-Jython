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
import threading
from ab.org.allbinary.logic.communication.sql.AbSqlColumn import AbSqlColumn


@java_inherited_overloads
class AbSqlRow(AbSqlColumn):
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("EQUAL_QUOTE", None)
        vars(self).setdefault("ESCAPE_QUOTES", None)
        vars(self).setdefault("GET_ROW", None)
        vars(self).setdefault("METHOD_GET_ROW", None)
        vars(self).setdefault("METHOD_GET_ROWS", None)
        vars(self).setdefault("METHOD_GET_ALL_ROWS", None)
        vars(self).setdefault("METHOD_UPDATE_WHERE", None)
        vars(self).setdefault("METHOD_GET_ROWS_WHERE_BETWEEN", None)
        vars(self).setdefault("METHOD_DELETE_WHERE", None)
        vars(self).setdefault("ROW_VALUE_LABEL", None)
        vars(self).setdefault("ROW_VALUES_LABEL", None)
        vars(self).setdefault("NO_RESULTS_IN_RESULT_SET", None)
        vars(self).setdefault("COLUMN_NAME_LABEL", None)
        vars(self).setdefault("INSERT_END", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.EQUAL_QUOTE = "=\""
        self.ESCAPE_QUOTES = "\\\""
        self.GET_ROW = "Row Value: "
        self.METHOD_GET_ROW = "getRow()"
        self.METHOD_GET_ROWS = "getRows()"
        self.METHOD_GET_ALL_ROWS = "getAllRows()"
        self.METHOD_UPDATE_WHERE = "updateWhere()"
        self.METHOD_GET_ROWS_WHERE_BETWEEN = "getRowsWhereBetween()"
        self.METHOD_DELETE_WHERE = "deleteWhere()"
        self.ROW_VALUE_LABEL = "Row Value: "
        self.ROW_VALUES_LABEL = "Row Values: "
        self.NO_RESULTS_IN_RESULT_SET = "No Results in ResultSet"
        self.COLUMN_NAME_LABEL = "columnName: "
        self.INSERT_END = "')"
    

    @java_hints(databaseConnectionInfoInterface="DbConnectionInfo")
    def __init__(self, databaseConnectionInfoInterface):
        AbSqlRow._java_defaults(self)
        from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        super(AbSqlRow, self).__init__(databaseConnectionInfoInterface)
        AbSqlRow._init_fields(self)
    

    @java_hints(value="str")
    def getValue(self, value):
        with self._lock:
            return AbSqlRow.__dict__["_getValue_unlocked"].__get__(self, AbSqlRow)(value)

    @java_hints(value="str")
    def _getValue_unlocked(self, value):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        if StringValidationUtil.getInstance().isEmpty(value):
            return self.stringUtil.EMPTY_STRING
        else:
            return value
    

    @java_hints(key="str", value="str", updatedKeyValuePairs="HashMap")
    def updateWhere_j3(self, key, value, updatedKeyValuePairs):
        with self._lock:
            return AbSqlRow.__dict__["_updateWhere_j3_unlocked"].__get__(self, AbSqlRow)(key, value, updatedKeyValuePairs)

    @java_hints(key="str", value="str", updatedKeyValuePairs="HashMap")
    def _updateWhere_j3_unlocked(self, key, value, updatedKeyValuePairs):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.UPDATE)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.SET)
        try:
            keyArray = updatedKeyValuePairs.keySet().toArray()
            size = len(keyArray)
            for i in range(0, size):
                columnName = unicode(keyArray[i])
                stringBuffer.append(self.commonSeps.SPACE)
                stringBuffer.append(columnName)
                stringBuffer.append(self.EQUAL_QUOTE)
                columnValue = updatedKeyValuePairs.get(columnName)
                if columnValue is None:
                    columnValue = self.stringUtil.EMPTY_STRING
                else:
                    columnValue = Replace(self.sqlStrings.CLOSE_QUOTE, self.ESCAPE_QUOTES).all(columnValue)
                stringBuffer.append(self.getValue(columnValue))
                stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
                if i < (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                    stringBuffer.append(self.commonSeps.COMMA)
            stringBuffer.append(self.sqlStrings.WHERE)
            stringBuffer.append(key)
            stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
            stringBuffer.append(self.getValue(value))
            stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
            sqlStatement = unicode(stringBuffer)
            self.executeSQLStatement(sqlStatement)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF((self.SUCCESS_SQL_STATEMENT if self.SUCCESS_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self, self.METHOD_UPDATE_WHERE)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + java_str(stringBuffer), self, self.METHOD_UPDATE_WHERE, e)
    

    # throws Exception
    @java_hints(whereKeyValuePairs="HashMap", updatedKeyValuePairs="HashMap")
    def updateWhere_j2(self, whereKeyValuePairs, updatedKeyValuePairs):
        with self._lock:
            return AbSqlRow.__dict__["_updateWhere_j2_unlocked"].__get__(self, AbSqlRow)(whereKeyValuePairs, updatedKeyValuePairs)

    @java_hints(whereKeyValuePairs="HashMap", updatedKeyValuePairs="HashMap")
    def _updateWhere_j2_unlocked(self, whereKeyValuePairs, updatedKeyValuePairs):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.UPDATE)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.SET)
        try:
            keyArray = updatedKeyValuePairs.keySet().toArray()
            size = len(keyArray)
            for i in range(0, size):
                columnName = unicode(keyArray[i])
                stringBuffer.append(self.commonSeps.SPACE)
                stringBuffer.append(columnName)
                stringBuffer.append(self.EQUAL_QUOTE)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF((self.COLUMN_NAME_LABEL if self.COLUMN_NAME_LABEL is not None else "null") + (columnName if columnName is not None else "null"), self, self.METHOD_UPDATE_WHERE)
                columnValue = updatedKeyValuePairs.get(columnName)
                if columnValue is None:
                    columnValue = self.stringUtil.EMPTY_STRING
                else:
                    columnValue = Replace(self.sqlStrings.CLOSE_QUOTE, self.ESCAPE_QUOTES).all(columnValue)
                stringBuffer.append(self.getValue(columnValue))
                stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
                if i < (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                    stringBuffer.append(self.commonSeps.COMMA)
            stringBuffer.append(self.sqlStrings.WHERE)
            set = whereKeyValuePairs.keySet()
            keyArray2 = set.toArray()
            size2 = len(keyArray2)
            for i in range(0, size2):
                key = keyArray2[i]
                value = whereKeyValuePairs.get(key)
                if True:
                    stringBuffer.append(key)
                    stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
                    stringBuffer.append(self.getValue(value))
                    stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
                    if i < (_jw if [_jw for _jw in (size2 - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                        stringBuffer.append(self.sqlStrings.AND)
            sqlStatement = unicode(stringBuffer)
            self.executeSQLStatement(sqlStatement)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF((self.SUCCESS_SQL_STATEMENT if self.SUCCESS_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self, self.METHOD_UPDATE_WHERE)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + java_str(stringBuffer), self, self.METHOD_UPDATE_WHERE, e)
            raise e

    def updateWhere(self, *args):
        implementation = AbSqlRow.__dict__.get("updateWhere_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbSqlRow)(*args)
        return super(AbSqlRow, self).updateWhere(*args)
    

    @java_hints(key="str", value="str")
    def deleteWhere_j2(self, key, value):
        with self._lock:
            return AbSqlRow.__dict__["_deleteWhere_j2_unlocked"].__get__(self, AbSqlRow)(key, value)

    @java_hints(key="str", value="str")
    def _deleteWhere_j2_unlocked(self, key, value):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.DELETE)
        stringBuffer.append(self.sqlStrings.FROM)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.WHERE)
        stringBuffer.append(key)
        stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
        stringBuffer.append(value)
        stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
        try:
            sqlStatement = unicode(stringBuffer)
            self.executeSQLStatement(sqlStatement)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF((self.SUCCESS_SQL_STATEMENT if self.SUCCESS_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self, self.METHOD_DELETE_WHERE)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + (_js if [_js for _js in (unicode(stringBuffer),)][0] is not None else "null"), self, self.METHOD_DELETE_WHERE, e)
    

    @java_hints(keysAndValues="HashMap")
    def deleteWhere_j1(self, keysAndValues):
        with self._lock:
            return AbSqlRow.__dict__["_deleteWhere_j1_unlocked"].__get__(self, AbSqlRow)(keysAndValues)

    @java_hints(keysAndValues="HashMap")
    def _deleteWhere_j1_unlocked(self, keysAndValues):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.DELETE)
        stringBuffer.append(self.sqlStrings.FROM)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.WHERE)
        try:
            set = keysAndValues.keySet()
            keyArray = set.toArray()
            size = len(keyArray)
            for i in range(0, size):
                key = keyArray[i]
                value = java_new_string(keysAndValues.get(key))
                stringBuffer.append(key)
                stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
                stringBuffer.append(self.getValue(value))
                stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
                if i < (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                    stringBuffer.append(self.sqlStrings.AND)
            sqlStatement = unicode(stringBuffer)
            self.executeSQLStatement(sqlStatement)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF((self.SUCCESS_SQL_STATEMENT if self.SUCCESS_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self, self.METHOD_DELETE_WHERE)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + (_js if [_js for _js in (unicode(stringBuffer),)][0] is not None else "null"), self, self.METHOD_DELETE_WHERE, e)

    def deleteWhere(self, *args):
        implementation = AbSqlRow.__dict__.get("deleteWhere_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbSqlRow)(*args)
        return super(AbSqlRow, self).deleteWhere(*args)
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.INSERT_INTO)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.VALUES)
        try:
            i = 0
            while i < (_jw if [_jw for _jw in (values.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                value = self.getValue(values.get(i))
                value = Replace(self.sqlStrings.ESCAPE, self.sqlStrings.DOUBLE_ESCAPE).all(value)
                stringBuffer.append(value)
                stringBuffer.append(self.sqlStrings.SINGLE_QUOTE_COMMA_SEP)
                i += 1
            value = self.getValue(values.get((_jw if [_jw for _jw in (values.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
            value = Replace(self.sqlStrings.ESCAPE, self.sqlStrings.DOUBLE_ESCAPE).all(value)
            stringBuffer.append(value)
            stringBuffer.append(self.INSERT_END)
            sqlStatement = unicode(stringBuffer)
            self.executeSQLStatement(sqlStatement)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF((self.SUCCESS_SQL_STATEMENT if self.SUCCESS_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self, self.INSERT)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + (_js if [_js for _js in (unicode(stringBuffer),)][0] is not None else "null"), self, self.INSERT, e)
    

    @java_hints(keysAndValues="HashMap")
    def getRow(self, keysAndValues):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT_ALL_FROM)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.WHERE)
        try:
            result = None
            set = keysAndValues.keySet()
            keyArray = set.toArray()
            size = len(keyArray)
            for index in range(0, size):
                key = keyArray[index]
                value = java_new_string(keysAndValues.get(key))
                stringBuffer.append(key)
                stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
                stringBuffer.append(self.getValue(value))
                stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
                if index < (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                    stringBuffer.append(self.sqlStrings.AND)
            sqlStatement = unicode(stringBuffer)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF((self.sqlStrings.SQL_STATEMENT_LABEL if self.sqlStrings.SQL_STATEMENT_LABEL is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self, self.METHOD_GET_ROW)
            rset = self.executeSQLStatement(sqlStatement)
            resultSetMetaData = rset.getMetaData()
            while rset.next():
                result = self.stdUtil.createHashMap()
                columnCount = resultSetMetaData.getColumnCount()
                for index in range(1, columnCount + 1):
                    columnName = resultSetMetaData.getColumnName(index)
                    field = rset.getString(columnName)
                    result.put(columnName, field)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF((self.ROW_VALUE_LABEL if self.ROW_VALUE_LABEL is not None else "null") + (_js if [_js for _js in (unicode(result),)][0] is not None else "null"), self, self.METHOD_GET_ROW)
                return result
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.putF(self.NO_RESULTS_IN_RESULT_SET, self, self.METHOD_GET_ROW)
            return None
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + java_str(stringBuffer), self, self.METHOD_GET_ROW, e)
            return None
    

    @java_hints(keysAndValues="HashMap")
    def getRows_j1(self, keysAndValues):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return self.getRows(keysAndValues, StringUtil.getInstance().EMPTY_STRING)
    

    @java_hints(keysAndValues="HashMap", more="str")
    def getRows_j2(self, keysAndValues, more):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT_ALL_FROM)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.WHERE)
        try:
            rows = BasicArrayListD()
            set = keysAndValues.keySet()
            keyArray = set.toArray()
            size = len(keyArray)
            for index in range(0, size):
                key = keyArray[index]
                value = java_new_string(keysAndValues.get(key))
                stringBuffer.append(key)
                stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
                stringBuffer.append(self.getValue(value))
                stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
                if index < (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                    stringBuffer.append(self.sqlStrings.AND)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF((self.sqlStrings.SQL_STATEMENT_LABEL if self.sqlStrings.SQL_STATEMENT_LABEL is not None else "null") + java_str(stringBuffer), self, self.METHOD_GET_ROWS)
            stringBuffer.append(more)
            sqlStatement = unicode(stringBuffer)
            rset = self.executeSQLStatement(sqlStatement)
            resultSetMetaData = rset.getMetaData()
            while rset.next():
                result = self.stdUtil.createHashMap()
                columnCount = resultSetMetaData.getColumnCount()
                for index in range(1, columnCount + 1):
                    columnName = resultSetMetaData.getColumnName(index)
                    field = rset.getString(columnName)
                    result.put(columnName, field)
                resultAsString = unicode(result)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF((self.GET_ROW if self.GET_ROW is not None else "null") + (resultAsString if resultAsString is not None else "null"), self, self.METHOD_GET_ROWS)
                rows.add(result)
            return rows
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + java_str(stringBuffer), self, self.METHOD_GET_ROWS, e)
            return None

    def getRows(self, *args):
        implementation = AbSqlRow.__dict__.get("getRows_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbSqlRow)(*args)
        return super(AbSqlRow, self).getRows(*args)
    

    def getAllRows(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT_ALL_FROM)
        stringBuffer.append(self.getTableName())
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF((self.sqlStrings.SQL_STATEMENT_LABEL if self.sqlStrings.SQL_STATEMENT_LABEL is not None else "null") + java_str(stringBuffer), self, self.METHOD_GET_ALL_ROWS)
            rows = BasicArrayListD()
            sqlStatement = unicode(stringBuffer)
            rset = self.executeSQLStatement(sqlStatement)
            resultSetMetaData = rset.getMetaData()
            while rset.next():
                result = self.stdUtil.createHashMap()
                columnCount = resultSetMetaData.getColumnCount()
                for index in range(1, columnCount + 1):
                    columnName = resultSetMetaData.getColumnName(index)
                    field = rset.getString(columnName)
                    result.put(columnName, field)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF((self.ROW_VALUES_LABEL if self.ROW_VALUES_LABEL is not None else "null") + (_js if [_js for _js in (unicode(result),)][0] is not None else "null"), self, self.METHOD_GET_ALL_ROWS)
                rows.add(result)
            return rows
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + java_str(stringBuffer), self, self.METHOD_GET_ALL_ROWS, e)
            return None
    

    @java_hints(whereKeyValuePairs="HashMap", betweenColumn="str", smallest="str", largest="str")
    def getRowsWhereBetween_j4(self, whereKeyValuePairs, betweenColumn, smallest, largest):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT_ALL_FROM)
        stringBuffer.append(self.getTableName())
        try:
            rows = BasicArrayListD()
            stringBuffer.append(self.sqlStrings.WHERE)
            set = whereKeyValuePairs.keySet()
            key = None
            value = None
            keyArray = set.toArray()
            size = len(keyArray)
            for index in range(0, size):
                key = keyArray[index]
                value = whereKeyValuePairs.get(key)
                stringBuffer.append(key)
                stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
                stringBuffer.append(self.getValue(value))
                stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
                stringBuffer.append(self.sqlStrings.AND)
            stringBuffer.append(betweenColumn)
            stringBuffer.append(self.sqlStrings.MORE_THAN_QUOTE)
            stringBuffer.append(smallest)
            stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
            stringBuffer.append(self.sqlStrings.AND)
            stringBuffer.append(betweenColumn)
            stringBuffer.append(self.sqlStrings.LESS_THAN_QUOTE)
            stringBuffer.append(largest)
            stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
            sqlStatement = unicode(stringBuffer)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF((self.sqlStrings.SQL_STATEMENT_LABEL if self.sqlStrings.SQL_STATEMENT_LABEL is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self, self.METHOD_GET_ROWS_WHERE_BETWEEN)
            rset = self.executeSQLStatement(sqlStatement)
            resultSetMetaData = rset.getMetaData()
            result = None
            columnNames = None
            columnCount = 0
            columnName = None
            field = None
            while rset.next():
                result = self.stdUtil.createHashMap()
                columnNames = BasicArrayListD()
                columnCount = resultSetMetaData.getColumnCount()
                for index in range(1, columnCount + 1):
                    columnName = resultSetMetaData.getColumnName(index)
                    field = rset.getString(columnName)
                    result.put(columnName, field)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF((self.ROW_VALUE_LABEL if self.ROW_VALUE_LABEL is not None else "null") + (_js if [_js for _js in (unicode(result),)][0] is not None else "null"), self, self.METHOD_GET_ROWS_WHERE_BETWEEN)
                rows.add(result)
            return rows
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + java_str(stringBuffer), self, self.METHOD_GET_ROWS_WHERE_BETWEEN, e)
            return None
    

    @java_hints(betweenColumn="str", smallest="str", largest="str")
    def getRowsWhereBetween_j3(self, betweenColumn, smallest, largest):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT_ALL_FROM)
        stringBuffer.append(self.getTableName())
        try:
            rows = BasicArrayListD()
            stringBuffer.append(self.sqlStrings.WHERE)
            stringBuffer.append(betweenColumn)
            stringBuffer.append(self.sqlStrings.MORE_THAN_QUOTE)
            stringBuffer.append(smallest)
            stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
            stringBuffer.append(self.sqlStrings.AND)
            stringBuffer.append(betweenColumn)
            stringBuffer.append(self.sqlStrings.LESS_THAN_QUOTE)
            stringBuffer.append(largest)
            stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
            sqlStatement = unicode(stringBuffer)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF((self.sqlStrings.SQL_STATEMENT_LABEL if self.sqlStrings.SQL_STATEMENT_LABEL is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self, self.METHOD_GET_ROWS_WHERE_BETWEEN)
            rset = self.executeSQLStatement(sqlStatement)
            resultSetMetaData = rset.getMetaData()
            columnName = None
            field = None
            result = None
            columnNames = None
            columnCount = 0
            while rset.next():
                result = self.stdUtil.createHashMap()
                columnNames = BasicArrayListD()
                columnCount = resultSetMetaData.getColumnCount()
                for index in range(1, columnCount + 1):
                    columnName = resultSetMetaData.getColumnName(index)
                    field = rset.getString(columnName)
                    result.put(columnName, field)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF((self.ROW_VALUE_LABEL if self.ROW_VALUE_LABEL is not None else "null") + (_js if [_js for _js in (unicode(result),)][0] is not None else "null"), self, self.METHOD_GET_ROWS_WHERE_BETWEEN)
                rows.add(result)
            return rows
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + java_str(stringBuffer), self, self.METHOD_GET_ROWS_WHERE_BETWEEN, e)
            return None

    def getRowsWhereBetween(self, *args):
        implementation = AbSqlRow.__dict__.get("getRowsWhereBetween_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbSqlRow)(*args)
        return super(AbSqlRow, self).getRowsWhereBetween(*args)
# from java.sql.ResultSet import ResultSet
# from java.sql.ResultSetMetaData import ResultSetMetaData
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


