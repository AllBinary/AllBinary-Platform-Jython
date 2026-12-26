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
# package org.allbinary.log

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FileLog(object):
    stringUtil = None
    logLength = 33000000
    logPath = "g:\\log\\"
    extension = None
    fileName = None
    backupFileName = None
    ORG_ALLBINARY = "org.allbinary: "
    firstTime = True
    logFile = None
    logFileBak = None
    fileOut = None
    backupIndex = 0
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    @staticmethod
    def createLogFile():
        with FileLog._lock:
            return FileLog._createLogFile_unlocked()

    @staticmethod
    def _createLogFile_unlocked():
        from ab.java.io.File import File
        from ab.java.io.FileWriter import FileWriter
        try:
            FileLog.logFile = File(FileLog.logPath, FileLog.fileName)
            if not (FileLog.firstTime):
                FileLog.fileOut = BufferedWriter(FileWriter(FileLog.logFile))
            else:
                FileLog.firstTime = False
                raFile = RandomAccessFile(FileLog.logFile, "rw")
                raFile.seek(raFile.length())
                FileLog.fileOut = BufferedWriter(FileWriter(raFile.getFD()))
            canWrite = FileLog.logFile.canWrite()
            return canWrite
        except Exception as e:
            print("Error Creating Log: " + java_str(e))
            return False
    

    @staticmethod
    def createLogFileBackup():
        with FileLog._lock:
            return FileLog._createLogFileBackup_unlocked()

    @staticmethod
    def _createLogFileBackup_unlocked():
        from ab.java.io.BufferedReader import BufferedReader
        from ab.java.io.File import File
        from ab.java.io.FileWriter import FileWriter
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            stringMaker = StringMaker()
            FileLog.logFileBak = File(FileLog.logPath, unicode(stringMaker.append(FileLog.backupFileName).append(CommonSeps.getInstance().PERIOD).appendint(FileLog.backupIndex)))
            while java_predicate(FileLog.logFileBak, "isFile"):
                FileLog.backupIndex = FileLog.backupIndex + 1 if FileLog.backupIndex != 2147483647 else -2147483648
                stringMaker.delete(0, stringMaker.length())
                FileLog.logFileBak = File(FileLog.logPath, unicode(stringMaker.append(FileLog.backupFileName).append(CommonSeps.getInstance().PERIOD).appendint(FileLog.backupIndex)))
            line = ""
            tmpOut = BufferedWriter(FileWriter(FileLog.logFileBak))
            tmpIn = BufferedReader(FileReader(FileLog.logFile))
            while tmpIn.ready():
                line = tmpIn.readLine()
                tmpOut.write(line, 0, len(line))
                tmpOut.newLine()
            tmpOut.flush()
            tmpOut.close()
            tmpIn.close()
            FileLog.logFile.delete()
            return True
        except Exception as e:
            print("Error Creating Backup: " + java_str(e))
            return False
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(specialMessage="str", anyType="object", functionName="str")
    def put_j3_1(specialMessage, anyType, functionName):
        with FileLog._lock:
            return FileLog._put_j3_1_unlocked(specialMessage, anyType, functionName)

    @staticmethod
    @java_hints(specialMessage="str", anyType="object", functionName="str")
    def _put_j3_1_unlocked(specialMessage, anyType, functionName):
        return getattr(FileLog, "put_j4_1", FileLog.put)(specialMessage, anyType, functionName, None)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="BaseException")
    def put_j4_1(specialMessage, anyType, functionName, exception):
        with FileLog._lock:
            return FileLog._put_j4_1_unlocked(specialMessage, anyType, functionName, exception)

    @staticmethod
    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="BaseException")
    def _put_j4_1_unlocked(specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        try:
            if FileLog.firstTime == True:
                FileLog.createLogFileBackup()
                if FileLog.createLogFile() == False:
                    return unicode("Log File Creation Error")
            length = FileLog.logFile.length()
            if length > FileLog.logLength:
                if not (FileLog.createLogFileBackup()) or FileLog.createLogFile() == False:
                    return unicode("Couldn't Create a Backup file")
            className = java_new_string(FileLog.stringUtil.NULL_STRING)
            if functionName is None:
                functionName = java_new_string(FileLog.stringUtil.NULL_STRING)
            if specialMessage is None:
                specialMessage = java_new_string(FileLog.stringUtil.NULL_STRING)
            if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType)) is not None:
                className = java_new_string(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType)))
            message = LogFormatUtil.getInstance().get(className, functionName, specialMessage, exception)
            FileLog.fileOut.write(message, 0, len(message))
            FileLog.fileOut.newLine()
            FileLog.fileOut.flush()
            return java_new_string((FileLog.ORG_ALLBINARY if FileLog.ORG_ALLBINARY is not None else "null") + (message if message is not None else "null"))
        except Exception as e:
            return java_new_string("Error: " + java_str(e))
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(specialMessage="str", className="str", functionName="str")
    def put_j3_2(specialMessage, className, functionName):
        with FileLog._lock:
            return FileLog._put_j3_2_unlocked(specialMessage, className, functionName)

    @staticmethod
    @java_hints(specialMessage="str", className="str", functionName="str")
    def _put_j3_2_unlocked(specialMessage, className, functionName):
        return FileLog.put(specialMessage, className, functionName, None)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(specialMessage="str", className="str", functionName="str", exception="Exception")
    def put_j4_2(specialMessage, className, functionName, exception):
        with FileLog._lock:
            return FileLog._put_j4_2_unlocked(specialMessage, className, functionName, exception)

    @staticmethod
    @java_hints(specialMessage="str", className="str", functionName="str", exception="Exception")
    def _put_j4_2_unlocked(specialMessage, className, functionName, exception):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        try:
            if FileLog.firstTime == True:
                FileLog.createLogFileBackup()
                if FileLog.createLogFile() == False:
                    return unicode("Log File Creation Error")
            length = FileLog.logFile.length()
            if length > FileLog.logLength:
                if not (FileLog.createLogFileBackup()) or FileLog.createLogFile() == False:
                    return unicode("Couldn't Create a Backup file")
            if functionName is None:
                functionName = java_new_string(FileLog.stringUtil.NULL_STRING)
            if specialMessage is None:
                specialMessage = java_new_string(FileLog.stringUtil.NULL_STRING)
            message = LogFormatUtil.getInstance().get(className, functionName, specialMessage, exception)
            FileLog.fileOut.write(message, 0, len(message))
            FileLog.fileOut.newLine()
            FileLog.fileOut.flush()
            return java_new_string((FileLog.ORG_ALLBINARY if FileLog.ORG_ALLBINARY is not None else "null") + (message if message is not None else "null"))
        except Exception as e:
            return java_new_string("Error: " + java_str(e))

    @staticmethod
    def put(*args):
        if len(args) == 3 and True and (args[0] is None or isinstance(args[0], basestring)) and (args[1] is None or isinstance(args[1], basestring)) and (args[2] is None or isinstance(args[2], basestring)):
            return FileLog.put_j3_2(*args)
        if len(args) == 3:
            return FileLog.put_j3_1(*args)
        if len(args) == 4 and True and (args[0] is None or isinstance(args[0], basestring)) and (args[2] is None or isinstance(args[2], basestring)) and not isinstance(args[3], (basestring, list, int, long, float)):
            return FileLog.put_j4_1(*args)
        if len(args) == 4:
            return FileLog.put_j4_2(*args)
        return getattr(FileLog, "put_j" + unicode(len(args)))(*args)
    

    @staticmethod
    def getFilePath():
        return (FileLog.logPath if FileLog.logPath is not None else "null") + (FileLog.fileName if FileLog.fileName is not None else "null")
# from java.io.BufferedReader import BufferedReader
# from java.io.BufferedWriter import BufferedWriter
# from java.io.File import File
# from java.io.FileReader import FileReader
# from java.io.FileWriter import FileWriter
# from java.io.RandomAccessFile import RandomAccessFile
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
# from org.allbinary.logic.string.StringMaker import StringMaker


def _FileLog_stringUtil():
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return StringUtil.getInstance()

lazy_static(FileLog, "stringUtil", _FileLog_stringUtil)

def _FileLog_extension():
    return unicode("dat")

lazy_static(FileLog, "extension", _FileLog_extension)

def _FileLog_fileName():
    return java_new_string("log." + (FileLog.extension if FileLog.extension is not None else "null"))

lazy_static(FileLog, "fileName", _FileLog_fileName)

def _FileLog_backupFileName():
    return (FileLog.fileName + ".bak")

lazy_static(FileLog, "backupFileName", _FileLog_backupFileName)

def _FileLog_logFile():
    from ab.java.io.File import File
    return File(FileLog.logPath, FileLog.fileName)

lazy_static(FileLog, "logFile", _FileLog_logFile)

