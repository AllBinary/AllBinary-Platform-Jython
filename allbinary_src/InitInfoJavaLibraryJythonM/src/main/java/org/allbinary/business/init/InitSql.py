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
# package org.allbinary.business.init

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading


class InitSql(object):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.sql.SqlStrings import SqlStrings
        from ab.org.allbinary.logic.communication.sql.SqlTypeStrings import SqlTypeStrings
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.stringUtil = StringUtil.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.sqlTypeStrings = SqlTypeStrings.getInstance()
        self.sqlStrings = SqlStrings.getInstance()
        self.stdUtil = StdUtil.getInstance()
        self.INSERT = "insert"
        self.UPDATE = "update"
        if "databaseConnectionInfoInterface" not in vars(self): self.databaseConnectionInfoInterface = None
        if "userid" not in vars(self): self.userid = None
        if "password" not in vars(self): self.password = None
        if "tableName" not in vars(self): self.tableName = None
        if "conn" not in vars(self): self.conn = None
        if "useridAndPassword" not in vars(self): self.useridAndPassword = False
        self.SUCCESS_SQL_STATEMENT = "Success\nSQL Statement: "
        self.FAILED_SQL_STATEMENT = "Failed\nSQL Statement: "
        self.INIT_SQL = "InitSql"
        self.commonStrings = CommonStrings.getInstance()
        self.EQUAL_QUOTE = "=\""
        self.METHOD_GET_ROW = "getRow()"
        self.METHOD_UPDATE_WHERE = "updateWhere()"
        self.ROW_VALUE_LABEL = "Row Value: "
        self.NO_RESULTS_IN_RESULT_SET = "No Results in ResultSet"
        self.INSERT_END = "')"
    

    @java_hints(databaseConnectionInfoInterface="DbConnectionInfo")
    def __init__(self, databaseConnectionInfoInterface):
        from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        InitSql._init_fields(self)
        self.setDatabaseConnectionInfoInterface(databaseConnectionInfoInterface)
    

    @java_hints(tableName="str")
    def setTable(self, tableName):
        self.tableName = tableName
    

    @java_hints(databaseConnectionInfoInterface="DbConnectionInfo")
    def setDatabaseConnectionInfoInterface(self, databaseConnectionInfoInterface):
        from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        self.databaseConnectionInfoInterface = databaseConnectionInfoInterface
    

    @java_hints(tableData="str")
    def createTable(self, tableData):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            stringBuffer = StringMaker()
            stringBuffer.append("Creating Table: ")
            stringBuffer.append(tableData)
            PreLogUtil.put(unicode(stringBuffer), self.INIT_SQL, "createTable()")
            self.executeSQLStatement(tableData)
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                PreLogUtil.putOE(self.commonStrings.EXCEPTION, self.INIT_SQL, "createTable()", e)
            return False
    

    def dropTable(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        sqlStatement = (self.sqlStrings.DROP_TABLE if self.sqlStrings.DROP_TABLE is not None else "null") + (self.tableName if self.tableName is not None else "null")
        try:
            self.executeSQLStatement(sqlStatement)
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                PreLogUtil.putOE(self.commonStrings.EXCEPTION, self.INIT_SQL, "dropTables()", e)
            return False
    

    @java_hints(keysAndValues="HashMap")
    def getRow(self, keysAndValues):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT_ALL_FROM)
        stringBuffer.append(self.tableName)
        stringBuffer.append(self.sqlStrings.WHERE)
        try:
            result = None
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
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                PreLogUtil.put((self.sqlStrings.SQL_STATEMENT_LABEL if self.sqlStrings.SQL_STATEMENT_LABEL is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self.INIT_SQL, self.METHOD_GET_ROW)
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
                    PreLogUtil.put((self.ROW_VALUE_LABEL if self.ROW_VALUE_LABEL is not None else "null") + (_js if [_js for _js in (unicode(result),)][0] is not None else "null"), self.INIT_SQL, self.METHOD_GET_ROW)
                return result
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                PreLogUtil.put(self.NO_RESULTS_IN_RESULT_SET, self.INIT_SQL, self.METHOD_GET_ROW)
            return None
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                PreLogUtil.putOE((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + java_str(stringBuffer), self.INIT_SQL, self.METHOD_GET_ROW, e)
            return None
    

    @java_hints(key="str", value="str", updatedKeyValuePairs="HashMap")
    def updateWhere(self, key, value, updatedKeyValuePairs):
        with self._lock:
            return InitSql.__dict__["_updateWhere_unlocked"].__get__(self, InitSql)(key, value, updatedKeyValuePairs)

    @java_hints(key="str", value="str", updatedKeyValuePairs="HashMap")
    def _updateWhere_unlocked(self, key, value, updatedKeyValuePairs):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.UPDATE)
        stringBuffer.append(self.tableName)
        stringBuffer.append(self.sqlStrings.SET)
        try:
            columnArray = updatedKeyValuePairs.keySet().toArray()
            size = len(columnArray)
            for i in range(0, size):
                columnName = unicode(columnArray[i])
                stringBuffer.append(self.commonSeps.SPACE)
                stringBuffer.append(columnName)
                stringBuffer.append(self.EQUAL_QUOTE)
                columnValue = updatedKeyValuePairs.get(columnName)
                if columnValue is None:
                    columnValue = self.stringUtil.EMPTY_STRING
                else:
                    pass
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
                PreLogUtil.put((self.SUCCESS_SQL_STATEMENT if self.SUCCESS_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self.INIT_SQL, self.METHOD_UPDATE_WHERE)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                PreLogUtil.putOE((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + java_str(stringBuffer), self.INIT_SQL, self.METHOD_UPDATE_WHERE, e)
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.INSERT_INTO)
        stringBuffer.append(self.tableName)
        stringBuffer.append(self.sqlStrings.VALUES)
        try:
            size = values.size()
            for i in range(0, (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)):
                value = self.getValue(values.get(i))
                stringBuffer.append(value)
                stringBuffer.append(self.sqlStrings.SINGLE_QUOTE_COMMA_SEP)
            value = self.getValue(values.get((_jw if [_jw for _jw in (values.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
            stringBuffer.append(value)
            stringBuffer.append(self.INSERT_END)
            sqlStatement = unicode(stringBuffer)
            self.executeSQLStatement(sqlStatement)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                PreLogUtil.put((self.SUCCESS_SQL_STATEMENT if self.SUCCESS_SQL_STATEMENT is not None else "null") + (sqlStatement if sqlStatement is not None else "null"), self.INIT_SQL, self.INSERT)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                PreLogUtil.putOE((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + (_js if [_js for _js in (unicode(stringBuffer),)][0] is not None else "null"), self.INIT_SQL, self.INSERT, e)
    

    @java_hints(value="str")
    def getValue(self, value):
        with self._lock:
            return InitSql.__dict__["_getValue_unlocked"].__get__(self, InitSql)(value)

    @java_hints(value="str")
    def _getValue_unlocked(self, value):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        if StringValidationUtil.getInstance().isEmpty(value):
            return self.stringUtil.EMPTY_STRING
        else:
            return value
    

    # throws Exception, SQLException
    @java_hints(statement="str")
    def executeSQLStatement(self, statement):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if self.conn is None:
                self.initialize()
            stmt = self.conn.createStatement()
            stmt.execute(statement)
            rset = stmt.getResultSet()
            stmt.close()
            return rset
        except SQLException as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                PreLogUtil.putOE(self.commonStrings.EXCEPTION, self.INIT_SQL, "executeSQLStatement()", e)
            raise e
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                PreLogUtil.putOE(self.commonStrings.EXCEPTION, self.INIT_SQL, "executeSQLStatement()", e)
            raise e
    

    # throws SQLException
    def createConnection(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            if self.useridAndPassword == True:
                self.conn = DriverManager.getConnection(self.databaseConnectionInfoInterface.getUrl(), self.userid, self.password)
            else:
                self.conn = DriverManager.getConnection(self.databaseConnectionInfoInterface.getUrl())
        except SQLException as se:
            PreLogUtil.putOE(self.commonStrings.EXCEPTION, self.INIT_SQL, "createConnection()", se)
            raise se
    

    # throws Exception
    def initialize(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            try:
                jdbcDriver = self.databaseConnectionInfoInterface.getJdbcDriver()
                PreLogUtil.put(unicode(StringMaker().append("Loading DbConnnectionInfo: ").append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self.databaseConnectionInfoInterface))).append(" Driver: ").append(jdbcDriver)), self.INIT_SQL, "initialize()")
                (lambda jname: getattr(__import__("ab." + (jname), fromlist=["*"]), jname.rsplit(".", 1)[-1]))(jdbcDriver).newInstance()
            except Exception as e:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                    PreLogUtil.putOE("LoadDriver Failed: " + (_js if [_js for _js in (self.databaseConnectionInfoInterface.getJdbcDriver(),)][0] is not None else "null"), self.INIT_SQL, "initialize()", e)
                raise e
            if self.userid is None and self.password is None:
                self.useridAndPassword = True
            self.createConnection()
        except Exception as se:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                PreLogUtil.putOE(self.commonStrings.EXCEPTION, self.INIT_SQL, "initialize()", se)
            raise se
    

    def getDatabaseConnectionInfoInterface(self):
        from ab.org.allbinary.business.init.db.DatabaseConnectionInfoInterface import DatabaseConnectionInfoInterface
        return self.databaseConnectionInfoInterface
# from java.sql.Connection import Connection
# from java.sql.DriverManager import DriverManager
# from java.sql.ResultSet import ResultSet
# from java.sql.ResultSetMetaData import ResultSetMetaData
# from java.sql.SQLException import SQLException
# from java.sql.Statement import Statement
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.init.db.DatabaseConnectionInfoInterface import DatabaseConnectionInfoInterface
# from org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.communication.sql.SqlStrings import SqlStrings
# from org.allbinary.logic.communication.sql.SqlTypeStrings import SqlTypeStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings


