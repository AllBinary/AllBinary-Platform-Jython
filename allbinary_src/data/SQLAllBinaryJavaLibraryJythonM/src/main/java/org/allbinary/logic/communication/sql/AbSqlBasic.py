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

import time
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.ClassLoader import ClassLoader


class AbSqlBasic(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.communication.sql.connection.pool.SqlConnectionPool import SqlConnectionPool
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.sqlConnectionPool = SqlConnectionPool.getInstance()
        if "databaseConnectionInfoInterface" not in vars(self): self.databaseConnectionInfoInterface = None
        if "connectAttemptCounter" not in vars(self): self.connectAttemptCounter = 0
        if "conn" not in vars(self): self.conn = None
        self.stringUtil = StringUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.stdUtil = StdUtil.getInstance()
        self.sqlTypeStrings = SqlTypeStrings.getInstance()
        self.sqlStrings = SqlStrings.getInstance()
        self.INSERT = "insert"
        self.UPDATE = "update"
        self.FAILED_SQL_STATEMENT = "Failed\nSQL Statement: "
        self.SUCCESS_SQL_STATEMENT = "Success\nSQL Statement: "
        self.METHOD_EXECUTED_SQL_STATEMENT = "executedSQLStatement"
        self.METHOD_CREATE = "create"
        self.DATABASE_CREATED_LABEL = "Database Created: "
        self.DATABASE_CREATION_FAILED_LABEL = "Database Creation Failed: "
        self.SQL_CONNECTION_FAILED = "SQL Connection Failed"
        self.SQL_CONNECTION_RETRYING = "SQL Connection Retrying"
        self.SQL_CONNECTION_RETRY = "SQL Connection Retry"
        self.METHOD_CREATE_CONNECTION = "createConnection()"
        self.METHOD_INITIALIZE = "initialize"
        self.LOAD_JDBC_DRIVER_FAILED_LABEL = "Load JDBC Driver Failed: "
    

    @java_hints(databaseConnectionInfoInterface="DbConnectionInfo")
    def __init__(self, databaseConnectionInfoInterface):
        from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        AbSqlBasic._init_fields(self)
        self.databaseConnectionInfoInterface = databaseConnectionInfoInterface
        self.connectAttemptCounter = 0
        self.conn = None
    

    # throws SQLException
    @java_hints(statement="str")
    def executeSQLStatement(self, statement):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.initialize()
            stmt = self.conn.createStatement()
            stmt.execute(statement)
            rset = stmt.getResultSet()
            stmt.close()
            tempConnection = self.conn
            self.conn = None
            self.sqlConnectionPool.add(self.getDatabaseConnectionInfoInterface().getUrl(), tempConnection)
            return rset
        except SQLException as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.FAILED_SQL_STATEMENT if self.FAILED_SQL_STATEMENT is not None else "null") + (statement if statement is not None else "null"), self, self.METHOD_EXECUTED_SQL_STATEMENT, e)
            self.conn.close()
            self.conn = None
            raise e
    

    @java_hints(databaseName="str")
    def create(self, databaseName):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.executeSQLStatement((self.sqlStrings.CREATE_DATABASE if self.sqlStrings.CREATE_DATABASE is not None else "null") + (databaseName if databaseName is not None else "null"))
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF((self.DATABASE_CREATED_LABEL if self.DATABASE_CREATED_LABEL is not None else "null") + (databaseName if databaseName is not None else "null"), self, self.METHOD_CREATE)
            return (databaseName if databaseName is not None else "null") + (self.sqlStrings.CREATE_RETURN if self.sqlStrings.CREATE_RETURN is not None else "null")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put((self.DATABASE_CREATION_FAILED_LABEL if self.DATABASE_CREATION_FAILED_LABEL is not None else "null") + (databaseName if databaseName is not None else "null"), self, self.METHOD_CREATE, e)
            return (self.DATABASE_CREATION_FAILED_LABEL if self.DATABASE_CREATION_FAILED_LABEL is not None else "null") + (databaseName if databaseName is not None else "null")
    

    def createConnection(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.conn = self.sqlConnectionPool.get(self.getDatabaseConnectionInfoInterface().getUrl())
        except SQLException as se:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put(self.SQL_CONNECTION_RETRYING, self, self.METHOD_CREATE_CONNECTION, se)
            try:
                threading.current_thread().sleep(2000)
                if self.connectAttemptCounter < 10:
                    self.connectAttemptCounter = self.connectAttemptCounter + 1 if self.connectAttemptCounter != 2147483647 else -2147483648
                    self.initialize()
            except Exception as e:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                    self.logUtil.put((self.SQL_CONNECTION_RETRY if self.SQL_CONNECTION_RETRY is not None else "null") + (_js if [_js for _js in (unicode(se),)][0] is not None else "null"), self, self.METHOD_CREATE_CONNECTION, e)
    

    def initialize(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if True:
                try:
                    loader = threading.current_thread().getContextClassLoader()
                    jdbcDriverClass = loader.loadClass(self.getDatabaseConnectionInfoInterface().getJdbcDriver())
                    jdbcDriverClass()
                except Exception as e:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                        self.logUtil.put((self.LOAD_JDBC_DRIVER_FAILED_LABEL if self.LOAD_JDBC_DRIVER_FAILED_LABEL is not None else "null") + (_js if [_js for _js in (self.getDatabaseConnectionInfoInterface().getJdbcDriver(),)][0] is not None else "null"), self, self.METHOD_INITIALIZE, e)
            self.createConnection()
        except Exception as se:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put(self.SQL_CONNECTION_FAILED, self, self.METHOD_INITIALIZE, se)
    

    def getDatabaseConnectionInfoInterface(self):
        from ab.org.allbinary.business.init.db.DatabaseConnectionInfoInterface import DatabaseConnectionInfoInterface
        return self.databaseConnectionInfoInterface
    

    @java_hints(databaseConnectionInfoInterface="DbConnectionInfo")
    def setDatabaseConnectionInfoInterface(self, databaseConnectionInfoInterface):
        from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        self.databaseConnectionInfoInterface = databaseConnectionInfoInterface
# from java.sql.Connection import Connection
# from java.sql.ResultSet import ResultSet
# from java.sql.SQLException import SQLException
# from java.sql.Statement import Statement
# from org.allbinary.business.init.db.DatabaseConnectionInfoInterface import DatabaseConnectionInfoInterface
# from org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.sql.connection.pool.SqlConnectionPool import SqlConnectionPool
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
from ab.org.allbinary.logic.communication.sql.SqlTypeStrings import SqlTypeStrings
from ab.org.allbinary.logic.communication.sql.SqlStrings import SqlStrings


