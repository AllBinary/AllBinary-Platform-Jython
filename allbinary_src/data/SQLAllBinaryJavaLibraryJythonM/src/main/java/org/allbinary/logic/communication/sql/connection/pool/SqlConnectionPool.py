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
# package org.allbinary.logic.communication.sql.connection.pool

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SqlConnectionPool(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.lockObject = object()
        self.logUtil = LogUtil.getInstance()
        self.stdUtil = StdUtil.getInstance()
        self.connectionHashMap = None
        self.FIRST_NEW_CONNECTION_CREATED = "First New Connection Created: "
        self.FIRST = "First "
        self.NEW_CONNECTION_FOR = "New Connection For "
        self.CREATED = " Created"
        self.NUMBER_OF_SQL_CONNECTIONS_FOR = "Number Of Sql Connections for: "
        self.NUMBER_OF_SQL_CONNECTION_VECTORS = "Number Of Sql Connection Vectors: "
        self.IS = " is "
        self.CONNECTION_ALLREADY_CLOSED = "Connection AllReady Closed"
        self.METHOD_GET = "get()"
        self.METHOD_ADD = "add()"
    

    @staticmethod
    def getInstance():
        return SqlConnectionPool.instance
    

    def __init__(self):
        SqlConnectionPool._init_fields(self)
    

    # throws SQLException
    @java_hints(url="str")
    def get(self, url):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        with java_monitor(self.lockObject):
            if self.connectionHashMap is None:
                self.connectionHashMap = self.stdUtil.createHashMap()
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGPOOL):
                    self.logUtil.putF((self.FIRST_NEW_CONNECTION_CREATED if self.FIRST_NEW_CONNECTION_CREATED is not None else "null") + (url if url is not None else "null"), self, self.METHOD_GET)
                return DriverManager.getConnection(url)
            else:
                connectionVector = self.connectionHashMap.get(url)
                if connectionVector is None:
                    connectionVector = BasicArrayListD()
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGPOOL):
                        stringBuffer = StringMaker()
                        stringBuffer.append(self.FIRST)
                        stringBuffer.append(self.NEW_CONNECTION_FOR)
                        stringBuffer.append(url)
                        stringBuffer.append(self.CREATED)
                        self.logUtil.putF(unicode(stringBuffer), self, self.METHOD_GET)
                    return DriverManager.getConnection(url)
                elif connectionVector.size() == 0:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGPOOL):
                        self.logUtil.putF(unicode(StringMaker().append(self.NEW_CONNECTION_FOR).append(url).append(self.CREATED)), self, self.METHOD_GET)
                    return DriverManager.getConnection(url)
                else:
                    stringBuffer = StringMaker()
                    size = connectionVector.size()
                    for i in range(0, size):
                        sqlConnection = connectionVector.get(i)
                        if not (java_predicate(sqlConnection, "isClosed")):
                            connectionVector.remove(sqlConnection)
                            self.connectionHashMap.put(url, connectionVector)
                            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGPOOL):
                                stringBuffer.delete(0, stringBuffer.length())
                                stringBuffer.append(self.NUMBER_OF_SQL_CONNECTIONS_FOR)
                                stringBuffer.append(url)
                                stringBuffer.append(self.IS)
                                stringBuffer.appendint(connectionVector.size())
                                self.logUtil.putF((self.NUMBER_OF_SQL_CONNECTION_VECTORS if self.NUMBER_OF_SQL_CONNECTION_VECTORS is not None else "null") + unicode(self.connectionHashMap.size()), self, self.METHOD_GET)
                                self.logUtil.putF(unicode(stringBuffer), self, self.METHOD_GET)
                            return sqlConnection
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGPOOL):
                stringBuffer = StringMaker()
                stringBuffer.append(self.NEW_CONNECTION_FOR)
                stringBuffer.append(url)
                stringBuffer.append(self.CREATED)
                self.logUtil.putF(unicode(stringBuffer), self, self.METHOD_GET)
            return DriverManager.getConnection(url)
    

    # throws SQLException
    @java_hints(url="str", sqlConnection="Connection")
    def add(self, url, sqlConnection):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        with java_monitor(self.lockObject):
            if not (java_predicate(sqlConnection, "isClosed")):
                connectionVector = None
                if self.connectionHashMap is None:
                    self.connectionHashMap = self.stdUtil.createHashMap()
                    connectionVector = BasicArrayListD()
                    connectionVector.add(sqlConnection)
                else:
                    connectionVector = self.connectionHashMap.get(url)
                    if connectionVector is None:
                        connectionVector = BasicArrayListD()
                    connectionVector.add(sqlConnection)
                    self.connectionHashMap.put(url, connectionVector)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGPOOL):
                    stringBuffer = StringMaker()
                    stringBuffer.append(self.NUMBER_OF_SQL_CONNECTIONS_FOR)
                    stringBuffer.append(url)
                    stringBuffer.append(self.IS)
                    stringBuffer.appendint(connectionVector.size())
                    self.logUtil.putF((self.NUMBER_OF_SQL_CONNECTION_VECTORS if self.NUMBER_OF_SQL_CONNECTION_VECTORS is not None else "null") + unicode(self.connectionHashMap.size()), self, self.METHOD_ADD)
                    self.logUtil.putF(unicode(stringBuffer), self, self.METHOD_ADD)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGPOOL):
                self.logUtil.putF(self.CONNECTION_ALLREADY_CLOSED, self, self.METHOD_ADD)
# from java.sql.Connection import Connection
# from java.sql.DriverManager import DriverManager
# from java.sql.SQLException import SQLException
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _SqlConnectionPool_instance():
    return SqlConnectionPool()

lazy_static(SqlConnectionPool, "instance", _SqlConnectionPool_instance)

