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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.communication.sql.AbSqlTable import AbSqlTable


@java_inherited_overloads
class AbSqlColumn(AbSqlTable):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("LARGEST_INT_VALUE_IN_COLUMN", None)
        vars(self).setdefault("METHOD_GET_LARGETS_INTEGER_IN_COLUMN", None)
        vars(self).setdefault("METHOD_GET_COLUMN", None)
        vars(self).setdefault("METHOD_GET_COLUMN_WHERE", None)
        vars(self).setdefault("INVALID_RESULT", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.LARGEST_INT_VALUE_IN_COLUMN = "\nLargest Int Value in column: "
        self.METHOD_GET_LARGETS_INTEGER_IN_COLUMN = "getLargestIntegerInColumn"
        self.METHOD_GET_COLUMN = "getColumn"
        self.METHOD_GET_COLUMN_WHERE = "getColumnWhere"
        self.INVALID_RESULT = "-1"
    

    def __init__(self, databaseConnectionInfoInterface):
        AbSqlColumn._java_defaults(self)
        from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        super(AbSqlColumn, self).__init__(databaseConnectionInfoInterface)
        AbSqlColumn._init_fields(self)
    

    def getLargestIntegerInColumnWhere(self, columnName, key, value):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT)
        stringBuffer.append(columnName)
        stringBuffer.append(self.sqlStrings.FROM)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.WHERE)
        stringBuffer.append(key)
        stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
        stringBuffer.append(value)
        stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
        sqlStatement = unicode(stringBuffer)
        try:
            largest = 0
            rset = self.executeSQLStatement(sqlStatement)
            while rset.next():
                intValue = rset.getInt(columnName)
                if intValue > largest:
                    largest = intValue
            largestAsString = unicode(int(largest))
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(self.sqlStrings.SQL_STATEMENT_LABEL)
                stringBuffer.append(sqlStatement)
                stringBuffer.append(self.LARGEST_INT_VALUE_IN_COLUMN)
                stringBuffer.append(largestAsString)
                self.logUtil.putF(unicode(stringBuffer), self, self.METHOD_GET_LARGETS_INTEGER_IN_COLUMN)
            return largestAsString
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put(unicode(self.FAILED_SQL_STATEMENT) + sqlStatement, self, self.METHOD_GET_LARGETS_INTEGER_IN_COLUMN, e)
            return self.INVALID_RESULT
    

    def getColumn(self, columnName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        column = BasicArrayListD()
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT)
        stringBuffer.append(columnName)
        stringBuffer.append(self.sqlStrings.FROM)
        stringBuffer.append(self.getTableName())
        sqlStatement = unicode(stringBuffer)
        try:
            rset = self.executeSQLStatement(sqlStatement)
            while rset.next():
                field = unicode(rset.getObject(columnName))
                column.add(field)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(self.sqlStrings.SQL_STATEMENT_LABEL)
                stringBuffer.append(sqlStatement)
                stringBuffer.append(self.sqlStrings.COLUMN_VALUE)
                stringBuffer.append(unicode(column))
                self.logUtil.putF(unicode(stringBuffer), self, self.METHOD_GET_COLUMN)
            return column
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put(unicode(self.FAILED_SQL_STATEMENT) + sqlStatement, self, self.METHOD_GET_COLUMN, e)
            return column
    

    def getColumnWhere(self, columnName, key, value):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.SELECT)
        stringBuffer.append(columnName)
        stringBuffer.append(self.sqlStrings.FROM)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.WHERE)
        stringBuffer.append(key)
        stringBuffer.append(self.sqlStrings.EQUAL_QUOTE)
        stringBuffer.append(value)
        stringBuffer.append(self.sqlStrings.CLOSE_QUOTE)
        sqlStatement = unicode(stringBuffer)
        column = BasicArrayListD()
        rset = None
        field = None
        try:
            rset = self.executeSQLStatement(sqlStatement)
            while rset.next():
                field = unicode(rset.getObject(columnName))
                column.add(field)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(self.sqlStrings.SQL_STATEMENT_LABEL)
                stringBuffer.append(sqlStatement)
                stringBuffer.append(self.sqlStrings.COLUMN_VALUE)
                stringBuffer.append(unicode(column))
                self.logUtil.putF(unicode(stringBuffer), self, self.METHOD_GET_COLUMN_WHERE)
            return column
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put(unicode(self.FAILED_SQL_STATEMENT) + sqlStatement, self, self.METHOD_GET_COLUMN_WHERE, e)
            return column
# from java.sql.ResultSet import ResultSet
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


