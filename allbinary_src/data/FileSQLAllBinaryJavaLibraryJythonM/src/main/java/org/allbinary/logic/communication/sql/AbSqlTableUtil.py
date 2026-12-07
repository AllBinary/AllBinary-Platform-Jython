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

from ab.java.lang.JavaRuntimeStatic import java_divide
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.util.Date import Date
import threading
from ab.java.lang.StringBuffer import StringBuilder
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AbSqlTableUtil(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil = LogUtil.getInstance()
        self.EXTENSION = ".adb"
        self.END = "')\n"
        self.SAVING_BACKUP_PATH = "Saving Backup: Path: "
        self.FILE_LABEL = " File: "
        self.METHOD_RESTORE_TABLE = "restoreTable()"
        self.METHOD_BACKUP_TABLE = "backupTable()"
        self.METHOD_BACKUP_FILE = "backupFile()"
        self.METHOD_GET_OUTPUT_STREAM = "getOutputStream()"
        self.TABLE_CREATION_SUCCESS = "Table Creation Successful: "
        self.DROPPED_SUCCESS = " Dropped Successfully"
        self.SAVING = "Saving: "
        self.APPENDING = "Appending: "
        self.TABLE_LABEL = "Table: "
        self.BACKUP_SUCCESS = " Backup Success"
        self.ERROR_CREATING = "Error Creating: "
        self.TOTAL_LABEL = " Total: "
        self.SECTION_LABEL = " Section: "
        self.DASH = " - "
        self.PORTION_RESTORED = " Portion Restored"
        self.specialCharArray = ['\n', '\f', '\r']
        self.NEW_LINE = "\\n"
        self.stringUtil = StringUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.sqlStrings = SqlStrings.getInstance()

    def __init__(self):
        AbSqlTableUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AbSqlTableUtil.instance
    

    def getOutputStream(self, backupPath, tableName):
        with self._lock:
            return AbSqlTableUtil.__dict__["_getOutputStream_unlocked"].__get__(self, AbSqlTableUtil)(backupPath, tableName)

    def _getOutputStream_unlocked(self, backupPath, tableName):
        from ab.org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.java.io.OutputStream import OutputStream
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            fileName = tableName + self.EXTENSION
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.SAVING + tableName, self, self.METHOD_GET_OUTPUT_STREAM)
            backupFilePath = AbPath(backupPath, fileName)
            backupFile = AbFile.createAbFile(backupFilePath)
            if backupFile.exists():
                self.backupFile(backupFilePath, backupPath, tableName)
                backupFile.delete()
            backupFile.createNewFile()
            outputStream = AbFileOutputStream(backupFile)
            return outputStream
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put("Create File", self, self.METHOD_GET_OUTPUT_STREAM, e)
            return None
    

    def backupFile(self, path, backupPath, tableName):
        with self._lock:
            return AbSqlTableUtil.__dict__["_backupFile_unlocked"].__get__(self, AbSqlTableUtil)(path, backupPath, tableName)

    def _backupFile_unlocked(self, path, backupPath, tableName):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            calendar = Calendar.getInstance()
            timeLong = int(calendar.getTimeInMillis())
            time = unicode(timeLong)
            stringBuffer = StringMaker()
            fileName = tableName + self.EXTENSION
            stringBuffer.append(backupPath)
            stringBuffer.append(AbPathData.getInstance().SEPARATOR)
            stringBuffer.append(time)
            backupAbPath = AbPath(unicode(stringBuffer))
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(self.SAVING_BACKUP_PATH)
                stringBuffer.append(backupAbPath.toFileSystemString())
                stringBuffer.append(self.FILE_LABEL)
                stringBuffer.append(fileName)
                self.logUtil.putF(unicode(stringBuffer), self, self.METHOD_BACKUP_FILE)
            Directory.create(backupAbPath)
            backupFileBak = AbFile.createAbFile(backupAbPath.toFileSystemString())
            backupFileBak.createNewFile()
            FileUtil.getInstance().copy(path, backupAbPath)
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.METHOD_BACKUP_FILE, e)
            return False
    

    def convertNewLines(self, value):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        index = 0
        lastIndex = 0
        while index < len(value):
            index = value.find(self.specialCharArray[0], lastIndex)
            if index != -1:
                nextLine = value[lastIndex:index - 1]
                stringBuffer.append(nextLine)
                stringBuffer.append(self.NEW_LINE)
                lastIndex = index + 1
            else:
                break
        if lastIndex < len(value):
            stringBuffer.append(value[lastIndex:len(value)])
        return unicode(stringBuffer)
    

    def backupTable(self, abSqlTable):
        with self._lock:
            return AbSqlTableUtil.__dict__["_backupTable_unlocked"].__get__(self, AbSqlTableUtil)(abSqlTable)

    def _backupTable_unlocked(self, abSqlTable):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.java.io.OutputStream import OutputStream
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        tableName = abSqlTable.getTableName()
        try:
            count = 0
            sqlStatement = unicode(self.sqlStrings.SELECT_ALL_FROM) + tableName
            path = URLGLOBALS.getMainPath() + PATH_GLOBALS.getInstance().BACKUP_PATH
            if not (Directory.create(AbPath(path))):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF(self.ERROR_CREATING + unicode(path), self, self.METHOD_BACKUP_TABLE)
            rset = abSqlTable.executeSQLStatement(sqlStatement)
            rsmd = rset.getMetaData()
            colNum = rsmd.getColumnCount()
            QUERY_START = unicode(StringBuilder().append(self.sqlStrings.INSERT_INTO).append(tableName).append(self.sqlStrings.VALUES))
            stringBuffer = StringMaker()
            outputStream = self.getOutputStream(path, tableName)
            while rset.next():
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(QUERY_START)
                for i in range(1, colNum):
                    value = rset.getString(i)
                    stringBuffer.append(self.convertNewLines(value))
                    stringBuffer.append(self.sqlStrings.SINGLE_QUOTE_COMMA_SEP)
                stringBuffer.append(rset.getString(colNum))
                stringBuffer.append(self.END)
                sqlStatementLine = unicode(stringBuffer)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF(self.APPENDING + sqlStatementLine, self, self.METHOD_BACKUP_TABLE)
                outputStream.write(list(sqlStatementLine.encode()))
            StreamUtil.getInstance().close(outputStream)
            return self.TABLE_LABEL + tableName + self.BACKUP_SUCCESS
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put("Backup Table Failed\nSQL Statement", self, self.METHOD_BACKUP_TABLE, e)
            return self.TABLE_LABEL + tableName + " Backup Failed"
    

    def restoreTable(self, abSqlTable, portion):
        with self._lock:
            return AbSqlTableUtil.__dict__["_restoreTable_unlocked"].__get__(self, AbSqlTableUtil)(abSqlTable, portion)

    def _restoreTable_unlocked(self, abSqlTable, portion):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.business.installer.Portion import Portion
        from ab.org.allbinary.logic.io.BufferedLineReader import BufferedLineReader
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        tableName = abSqlTable.getTableName()
        try:
            path = URLGLOBALS.getMainPath() + PATH_GLOBALS.getInstance().BACKUP_PATH
            current = int(portion.getCurrent())
            if current == 0:
                if Directory.create(AbPath(path)):
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                        self.logUtil.putF(self.ERROR_CREATING + unicode(path), self, self.METHOD_RESTORE_TABLE)
            backupFile = AbFile.createAbFile(path, tableName + self.EXTENSION)
            bufferedLineReader = BufferedLineReader(backupFile)
            size = bufferedLineReader.getSize()
            section = java_divide(size, int(portion.getTotal())) + 1
            start = section * current
            end = start + section
            if end > size:
                end = size
            stringBuffer = StringMaker()
            stringBuffer.append(self.TOTAL_LABEL)
            stringBuffer.append(size)
            stringBuffer.append(self.SECTION_LABEL)
            stringBuffer.append(start)
            stringBuffer.append(self.DASH)
            stringBuffer.append(end)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(unicode(stringBuffer), self, self.METHOD_RESTORE_TABLE)
            bufferedLineReader.readUpToLines(start)
            line = self.stringUtil.EMPTY_STRING
            while bufferedLineReader.getCurrent() < end and bufferedLineReader.ready():
                line = bufferedLineReader.readLine()
                if len(line) > 1:
                    abSqlTable.executeSQLStatement(line)
            stringBuffer.append(self.commonSeps.SPACE)
            stringBuffer.append(self.TABLE_LABEL)
            stringBuffer.append(tableName)
            stringBuffer.append(self.PORTION_RESTORED)
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                self.logUtil.put("Restore Table Failed\nSQL Statement", self, self.METHOD_RESTORE_TABLE, e)
            stringBuffer = StringMaker()
            stringBuffer.append(self.TABLE_LABEL)
            stringBuffer.append(tableName)
            stringBuffer.append(" Restoration Failed")
            return unicode(stringBuffer)
# from org.allbinary.logic.string.StringMaker import StringMaker
# from java.sql.ResultSet import ResultSet
# from java.sql.ResultSetMetaData import ResultSetMetaData
# from java.util.Calendar import Calendar
# from org.allbinary.business.installer.Portion import Portion
# from org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
# from org.allbinary.logic.io.BufferedLineReader import BufferedLineReader
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileUtil import FileUtil
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
# from java.io.OutputStream import OutputStream
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
from ab.org.allbinary.logic.communication.sql.SqlStrings import SqlStrings


def _AbSqlTableUtil_instance():
    return AbSqlTableUtil()

lazy_static(AbSqlTableUtil, "instance", _AbSqlTableUtil_instance)

