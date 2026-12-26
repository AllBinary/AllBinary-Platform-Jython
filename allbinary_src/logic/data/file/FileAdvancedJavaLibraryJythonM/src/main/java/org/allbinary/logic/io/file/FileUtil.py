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
# package org.allbinary.logic.io.file

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import os
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


#data/init/views/TestStore/template/type/genericTemplateObjectConfig.xml
class FileUtil(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.lockObject = object()
        self.logUtil = LogUtil.getInstance()
        self.directory = Directory.getInstance()
        self.logConfigTypeFactory = LogConfigTypeFactory.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.streamUtil = StreamUtil.getInstance()
        self.WRITE_LABEL = "Write file: "
        self.DATA_LABEL = " data: "
        self.WRITE_METHOD = "write"
    

    @staticmethod
    def getInstance():
        return FileUtil.instance
    

    def __init__(self):
        FileUtil._init_fields(self)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(inputStream="InputStream", file="AbFile")
    def write_j2_1(self, inputStream, file):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
        dataOutputStream = DataOutputStreamFactory.getInstance().getInstanceForAbFile(file)
        (getattr(self, "write_j2_2", self.write) if type(self).__name__ == "FileUtil" else self.write)(inputStream, dataOutputStream)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(inputStream="InputStream", dataOutputStream="AbDataOutputStream")
    def write_j2_2(self, inputStream, dataOutputStream):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        try:
            dataOutputStream = StreamUtil.getInstance().get(inputStream, dataOutputStream, [0] * (16384))
            dataOutputStream.flush()
        finally:
            StreamUtil.getInstance().close(dataOutputStream)
    

    # throws Exception
    @java_hints(inputStream="InputStream", dataOutputStream="AbDataOutputStream", buffer="list[int]")
    def write_j3(self, inputStream, dataOutputStream, buffer):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        try:
            dataOutputStream = StreamUtil.getInstance().get(inputStream, dataOutputStream, buffer)
            dataOutputStream.flush()
        finally:
            StreamUtil.getInstance().close(dataOutputStream)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(dataInputStream="AbFileInputStream", dataOutputStream="AbDataOutputStream")
    def copy_j2_1(self, dataInputStream, dataOutputStream):
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        try:
            dataOutputStream = StreamUtil.getInstance().get(dataInputStream, dataOutputStream, [0] * (16384))
            dataOutputStream.flush()
        finally:
            StreamUtil.getInstance().close(dataOutputStream)
            StreamUtil.getInstance().close(dataInputStream)
    

    # throws Exception
    @java_hints(file="AbFile", path="AbPath", realPath="AbPath", cloud="str")
    def fixPath(self, file, path, realPath, cloud):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        beginIndex = file.getPath().find(cloud) + len(cloud)
        endIndex = file.getPath().find(file.getName())
        fixedPathString = (_js if [_js for _js in (realPath.toFileSystemString(),)][0] is not None else "null") + (_js if [_js for _js in (java_substring(file.getPath(), beginIndex, endIndex),)][0] is not None else "null")
        fixedPath = AbPath(fixedPathString, StringUtil.getInstance().EMPTY_STRING)
        (getattr(self.directory, "create_j1_1", self.directory.create) if type(self.directory).__name__ == "Directory" else self.directory.create)(fixedPath)
        string = fixedPath.toFileSystemString()
        if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
            self.logUtil.putF(string, self, "fixPath")
        outPath = AbPath(string, file.getName())
        return outPath
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(file="AbFile", path="AbPath", realPath="AbPath", cloud="str")
    def copyToCloud_j4_1(self, file, path, realPath, cloud):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        self.copyToCloud(file, path, realPath, cloud, False, False)
    

    # throws Exception
    @java_hints(file="AbFile", path="AbPath", realPath="AbPath", cloud="str", overwriteNewer="bool", overwriteAll="bool")
    def copyToCloud_j6(self, file, path, realPath, cloud, overwriteNewer, overwriteAll):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.AbFileLocalInputStream import AbFileLocalInputStream
        from ab.org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            outPath = self.fixPath(file, path, realPath, cloud)
            outFile = AbFile.createAbFileFromAbPath(outPath)
            if not (self.copyPrepare(file, outFile, overwriteNewer, overwriteAll)):
                return
            else:
                if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                    stringBuffer = StringMaker()
                    stringBuffer.append("Out File: ")
                    stringBuffer.append(outFile.getPath())
                    stringBuffer.append(" In File: ")
                    stringBuffer.append(file.getPath())
                    stringBuffer.append(" to cloud.")
                    self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), "copyToCloud")
            dataOutputStream = DataOutputStreamFactory.getInstance().getInstanceForAbFile(outFile)
            fileInputStream = AbFileLocalInputStream(file)
            (getattr(self, "copy_j2_1", self.copy) if type(self).__name__ == "FileUtil" else self.copy)(fileInputStream, dataOutputStream)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILEERROR):
                stringBuffer = StringMaker()
                stringBuffer.append("Error Copying File File: ")
                stringBuffer.append(unicode(file))
                stringBuffer.append(" to cloud.")
                self.logUtil.put(unicode(stringBuffer), FileUtil.getInstance(), "copyToCloud", e)
            raise e
    

    # throws Exception
    @java_hints(file="AbFile", outFile="AbFile")
    def copyToCloud_j2(self, file, outFile):
        (getattr(self, "copyToCloud_j4_2", self.copyToCloud) if type(self).__name__ == "FileUtil" else self.copyToCloud)(file, outFile, False, False)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(file="AbFile", outFile="AbFile", overwriteNewer="bool", overwriteAll="bool")
    def copyToCloud_j4_2(self, file, outFile, overwriteNewer, overwriteAll):
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.AbFileLocalInputStream import AbFileLocalInputStream
        from ab.org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            if not (self.copyPrepare(file, outFile, overwriteNewer, overwriteAll)):
                return
            else:
                if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                    stringBuffer.delete(0, stringBuffer.length())
                    stringBuffer.append("Out File: ")
                    stringBuffer.append(outFile.getPath())
                    stringBuffer.append(" In File: ")
                    stringBuffer.append(file.getPath())
                    stringBuffer.append(" to cloud.")
                    self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), "copyToCloud")
            dataOutputStream = DataOutputStreamFactory.getInstance().getInstanceForAbFile(outFile)
            fileInputStream = AbFileLocalInputStream(file)
            (getattr(self, "copy_j2_1", self.copy) if type(self).__name__ == "FileUtil" else self.copy)(fileInputStream, dataOutputStream)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILEERROR):
                stringBuffer = StringMaker()
                stringBuffer.append("Error Copying File File: ")
                stringBuffer.append(unicode(file))
                stringBuffer.append(" to cloud.")
                self.logUtil.put(unicode(stringBuffer), FileUtil.getInstance(), "copyToCloud", e)
            raise e

    def copyToCloud(self, *args):
        if len(args) == 4 and True and (args[0] is None or any(base.__name__ == "AbFile" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbPath" for base in type(args[1]).__mro__)) and (args[2] is None or any(base.__name__ == "AbPath" for base in type(args[2]).__mro__)) and (args[3] is None or isinstance(args[3], basestring)):
            return FileUtil.__dict__["copyToCloud_j4_1"].__get__(self, FileUtil)(*args)
        if len(args) == 4:
            return FileUtil.__dict__["copyToCloud_j4_2"].__get__(self, FileUtil)(*args)
        implementation = FileUtil.__dict__.get("copyToCloud_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FileUtil)(*args)
        return super(FileUtil, self).copyToCloud(*args)
    

    # throws Exception
    @java_hints(fromFile="AbFile", toFile="AbFile", overwriteNewer="bool", overwriteAll="bool")
    def copyPrepare(self, fromFile, toFile, overwriteNewer, overwriteAll):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if toFile.exists():
            stringBuffer = StringMaker()
            if overwriteAll:
                if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                    stringBuffer.delete(0, stringBuffer.length())
                    stringBuffer.append("Overwriting File: ")
                    stringBuffer.append(toFile.getPath())
                    self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), "copyFile")
                toFile.delete()
                toFile.createNewFile()
            elif toFile.lastModified() < fromFile.lastModified() and overwriteNewer:
                if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                    stringBuffer.delete(0, stringBuffer.length())
                    stringBuffer.append("Newer by: ")
                    stringBuffer.appendlong(int(fromFile.lastModified() - toFile.lastModified()))
                    stringBuffer.append("ms ")
                    stringBuffer.append("Copying File: ")
                    stringBuffer.append(toFile.getPath())
                    self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), "copyFile")
                toFile.delete()
                toFile.createNewFile()
            else:
                if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                    stringBuffer.delete(0, stringBuffer.length())
                    stringBuffer.append("File Already Exists")
                    if overwriteNewer:
                        stringBuffer.append(" And Is Not Older")
                    else:
                        stringBuffer.append(" And Not A In Overwrite Mode")
                    stringBuffer.append(CommonLabels.getInstance().COLON_SEP)
                    stringBuffer.append(toFile.getPath())
                    self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), "copyFile")
                return False
        else:
            toFile.createNewFile()
        return True
    

    # throws Exception
    @java_hints(fromFile="AbFile", toFile="AbFile")
    def copyFile_j2(self, fromFile, toFile):
        self.copyFile(fromFile, toFile, False, False)
    

    # throws Exception
    @java_hints(fromFile="AbFile", toFile="AbFile", overwriteNewer="bool", overwriteAll="bool")
    def copyFile_j4(self, fromFile, toFile, overwriteNewer, overwriteAll):
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                stringBuffer = StringMaker()
                stringBuffer.append("Copying ")
                stringBuffer.appendlong(fromFile.length())
                stringBuffer.append(" bytes from File: ")
                stringBuffer.append(fromFile.getPath())
                stringBuffer.append(" to: ")
                stringBuffer.append(toFile.getPath())
                self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), "copyFile")
            if not (self.copyPrepare(fromFile, toFile, overwriteNewer, overwriteAll)):
                return
            dataOutputStream = DataOutputStreamFactory.getInstance().getInstanceForAbFile(toFile)
            fileInputStream = AbFileInputStream.createFromAbFile(fromFile)
            (getattr(self, "copy_j2_1", self.copy) if type(self).__name__ == "FileUtil" else self.copy)(fileInputStream, dataOutputStream)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILEERROR):
                stringBuffer = StringMaker()
                stringBuffer.append("Error Copying File fromFile: ")
                stringBuffer.append(unicode(fromFile))
                stringBuffer.append(" to: ")
                stringBuffer.append(unicode(toFile))
                self.logUtil.put(unicode(stringBuffer), FileUtil.getInstance(), "copyFile", e)
            raise e

    def copyFile(self, *args):
        implementation = FileUtil.__dict__.get("copyFile_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FileUtil)(*args)
        return super(FileUtil, self).copyFile(*args)
    

    @staticmethod
    @java_hints(fromFile="AbFile")
    def getNewDirectory(fromFile):
        from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
        from ab.org.allbinary.logic.io.AbIOSystem import AbIOSystem
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        newDirectory = fromFile.getPath()
        separatorChar = FilePathData.getInstance().PATH_START
        if AbIOSystem.getInstance().isType("com.vobject.appengine.java.io"):
            separatorChar = AbPathData.getInstance().SEPARATOR
        lastIndex = newDirectory.rfind(separatorChar)
        if lastIndex >= len(newDirectory):
            newDirectory = java_substring(newDirectory, 0, (_jw if [_jw for _jw in (len(newDirectory) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            lastIndex = newDirectory.rfind(separatorChar)
        return java_substring(newDirectory, lastIndex, len(newDirectory))
    

    # throws Exception
    @java_hints(fromDirectoryAbPath="AbPath", toDirectoryAbPath="AbPath", overwriteNewer="bool", overwriteAll="bool", current="int", total="int")
    def copyDirectoryPortion(self, fromDirectoryAbPath, toDirectoryAbPath, overwriteNewer, overwriteAll, current, total):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        file = AbFile.createAbFileFromAbPath(fromDirectoryAbPath)
        if not (java_predicate(file, "isDirectory")):
            raise Exception("Not a directory: " + (_js if [_js for _js in (file.getPath(),)][0] is not None else "null"))
        fileList = (getattr(self.directory, "search_j2_2", self.directory.search) if type(self.directory).__name__ == "Directory" else self.directory.search)(file, True)
        size = fileList.size()
        stringBuffer = StringMaker()
        stringBuffer.append("Searched: ")
        stringBuffer.append(file.getPath())
        stringBuffer.append(" Total: ")
        stringBuffer.appendint(size)
        portion = (_jw if [_jw for _jw in (java_idiv(size, total) + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        start = (_jw if [_jw for _jw in (portion * current,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        end = (_jw if [_jw for _jw in (start + portion,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if end > size:
            end = size
        stringBuffer.append(" Section: ")
        stringBuffer.appendint(start)
        stringBuffer.append(" - ")
        stringBuffer.appendint(end)
        if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
            self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), "copySomeFilesToDirectory()")
        nextFile = None
        for index in range(start, end):
            nextFile = fileList.get(index)
            if java_predicate(nextFile, "isDirectory"):
                pass
            else:
                path = AbPath(nextFile.getPath(), StringUtil.getInstance().EMPTY_STRING).getPath()
                beginIndex = len(fromDirectoryAbPath.getPath())
                if path.find(URLGLOBALS.getWebappPath()) < 0:
                    beginIndex = (_jw if [_jw for _jw in (beginIndex - len(AbPath(URLGLOBALS.getWebappPath(), StringUtil.getInstance().EMPTY_STRING).getPath()),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                newPath = (_js if [_js for _js in (toDirectoryAbPath.toFileSystemString(),)][0] is not None else "null") + (_js if [_js for _js in (java_substring(path, beginIndex),)][0] is not None else "null")
                toFile = AbFile.createAbFileFromAbPath(AbPath(newPath, StringUtil.getInstance().EMPTY_STRING))
                self.copyFile(nextFile, toFile, overwriteNewer, overwriteAll)
    

    # throws Exception
    @java_hints(fromFile="AbFile", to="AbFile")
    def copyDirectory(self, fromFile, to):
        from ab.org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                stringBuffer = StringMaker()
                stringBuffer.append("Copying Directory from: ")
                stringBuffer.append(fromFile.getPath())
                stringBuffer.append(" to: ")
                stringBuffer.append(to.getPath())
                self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), "copyDirectory")
            newDirectory = FileUtil.getNewDirectory(fromFile)
            newDirectoryAbPath = AbPath((_js if [_js for _js in (to.getPath(),)][0] is not None else "null") + (_js if [_js for _js in (AbPathData.getInstance().SEPARATOR,)][0] is not None else "null") + (newDirectory if newDirectory is not None else "null"), StringUtil.getInstance().EMPTY_STRING)
            if not ((getattr(self.directory, "create_j1_1", self.directory.create) if type(self.directory).__name__ == "Directory" else self.directory.create)(newDirectoryAbPath)):
                raise Exception("Failed to create directory: " + java_str(newDirectoryAbPath))
            fileArray = FileWrapperUtil.wrapFiles(fromFile.listFiles())
            size = len(fileArray)
            if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                stringBuffer = StringMaker()
                stringBuffer.append("Copying ")
                stringBuffer.appendint(size)
                stringBuffer.append(" files from: ")
                stringBuffer.append(fromFile.getPath())
                stringBuffer.append(" to: ")
                stringBuffer.append(to.getPath())
                self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), "copyDirectory")
            file = None
            for index in range(0, size):
                file = fileArray[index]
                if java_predicate(file, "isFile"):
                    self.copyFile(file, AbFile.createAbFilePathAndName(unicode(newDirectoryAbPath), file.getName()))
                elif java_predicate(file, "isDirectory"):
                    self.copyDirectory(file, AbFile.createAbFileFromAbPath(newDirectoryAbPath))
                else:
                    raise Exception("File Copy Error")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILEERROR):
                stringBuffer = StringMaker()
                stringBuffer.append("Error Copying Directory fromFile: ")
                stringBuffer.append(unicode(fromFile))
                stringBuffer.append(" to: ")
                stringBuffer.append(unicode(to))
                self.logUtil.put(unicode(stringBuffer), FileUtil.getInstance(), "copyDirectory", e)
            raise e
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(fromAbPath="AbPath", to="AbPath")
    def copy_j2_2(self, fromAbPath, to):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.java.io.File import File
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        with java_monitor(self.lockObject):
            COPY = "copy"
            try:
                if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                    stringBuffer = StringMaker()
                    stringBuffer.append("Copying AbPaths from: ")
                    stringBuffer.append(unicode(fromAbPath))
                    stringBuffer.append(" to: ")
                    stringBuffer.append(unicode(to))
                    self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), COPY)
                if fromAbPath is None:
                    raise Exception("Cannot Copy From A Null Location")
                if to is None:
                    raise Exception("Cannot Copy To A Null Location")
                fromLocationFile = AbFile.createAbFileFromAbPath(fromAbPath)
                toLocationFile = AbFile.createAbFileFromAbPath(to)
                if java_predicate(fromLocationFile, "isFile"):
                    if java_predicate(toLocationFile, "isDirectory"):
                        file = AbFile.createAbFileWithChild(toLocationFile, fromLocationFile.getName())
                        self.copyFile(fromLocationFile, file)
                        if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                            stringBuffer = StringMaker()
                            stringBuffer.append("Copied file=")
                            stringBuffer.append(fromLocationFile.getName())
                            stringBuffer.append(" from: ")
                            stringBuffer.append(fromLocationFile.getPath())
                            stringBuffer.append(" to: ")
                            stringBuffer.append(toLocationFile.getPath())
                            self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), COPY)
                    else:
                        self.copyFile(fromLocationFile, toLocationFile)
                        if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                            stringBuffer = StringMaker()
                            stringBuffer.append("Copied file with new name ")
                            stringBuffer.append(" from: ")
                            stringBuffer.append(fromLocationFile.getPath())
                            stringBuffer.append(" to: ")
                            stringBuffer.append(toLocationFile.getPath())
                            self.logUtil.putF(unicode(stringBuffer), FileUtil.getInstance(), COPY)
                elif java_predicate(fromLocationFile, "isDirectory") and java_predicate(toLocationFile, "isDirectory"):
                    if fromAbPath.toFileSystemString()[(_jw if [_jw for _jw in (len(fromAbPath.toFileSystemString()) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)] == os.sep:
                        if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                            self.logUtil.putF("Copying subdirectories", FileUtil.getInstance(), COPY)
                        fileArray = FileWrapperUtil.wrapFiles(fromLocationFile.listFiles())
                        for index in range(0, len(fileArray)):
                            file = fileArray[index]
                            if java_predicate(file, "isFile"):
                                aFile = AbFile.createAbFileWithChild(toLocationFile, file.getName())
                                self.copyFile(file, aFile)
                            elif java_predicate(file, "isDirectory"):
                                self.copyDirectory(file, toLocationFile)
                            else:
                                raise Exception("File Copy Error")
                        if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                            self.logUtil.putF("Copied subdirectories", FileUtil.getInstance(), COPY)
                    else:
                        if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                            self.logUtil.putF("Copyinhg directory", FileUtil.getInstance(), COPY)
                        self.copyDirectory(fromLocationFile, toLocationFile)
                        if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILE):
                            self.logUtil.putF("Copied directory", FileUtil.getInstance(), COPY)
                return True
            except Exception as e:
                if LogConfigTypes.LOGGING.contains(self.logConfigTypeFactory.FILEERROR):
                    stringBuffer = StringMaker()
                    stringBuffer.append("Error Copying fromAbPath: ")
                    stringBuffer.append(unicode(fromAbPath))
                    stringBuffer.append(" to: ")
                    stringBuffer.append(unicode(to))
                    self.logUtil.put(unicode(stringBuffer), FileUtil.getInstance(), COPY, e)
                raise e

    def copy(self, *args):
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "AbFileInputStream" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbDataOutputStream" for base in type(args[1]).__mro__)):
            return FileUtil.__dict__["copy_j2_1"].__get__(self, FileUtil)(*args)
        if len(args) == 2:
            return FileUtil.__dict__["copy_j2_2"].__get__(self, FileUtil)(*args)
        implementation = FileUtil.__dict__.get("copy_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FileUtil)(*args)
        return super(FileUtil, self).copy(*args)
    

    @java_hints(file="AbFile", skipFiles="list[str]")
    def shouldSkip(self, file, skipFiles):
        size = len(skipFiles)
        skipFile = None
        for index in range(0, size):
            skipFile = skipFiles[index]
            if java_compare_to(file.getPath(), skipFile) == 0:
                return True
        return False
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(filePath="str", string="str")
    def write_j2_3(self, filePath, string):
        from ab.java.io.OutputStream import OutputStream
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        dataOutputStream = None
        try:
            PreLogUtil.put(unicode(StringMaker().append(self.WRITE_LABEL).append(filePath).append(self.DATA_LABEL).append(string)), self, self.WRITE_METHOD)
            fileInputStreamFactory = FileStreamFactory.getInstance()
            fileOutputStream = fileInputStreamFactory.getFileOutputStreamInstance(StringUtil.getInstance().EMPTY_STRING, filePath)
            dataOutputStream = AbDataOutputStream(fileOutputStream)
            dataOutputStream.write(java_get_bytes(string), 0, len(string))
            dataOutputStream.flush()
        finally:
            StreamUtil.getInstance().close(dataOutputStream)

    def write(self, *args):
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "InputStream" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbFile" for base in type(args[1]).__mro__)):
            return FileUtil.__dict__["write_j2_1"].__get__(self, FileUtil)(*args)
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "InputStream" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbDataOutputStream" for base in type(args[1]).__mro__)):
            return FileUtil.__dict__["write_j2_2"].__get__(self, FileUtil)(*args)
        if len(args) == 2:
            return FileUtil.__dict__["write_j2_3"].__get__(self, FileUtil)(*args)
        implementation = FileUtil.__dict__.get("write_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FileUtil)(*args)
        return super(FileUtil, self).write(*args)
    

    @java_hints(file="AbFile", max="int", byteArray1="list[int]")
    def loadFileAsList(self, file, max, byteArray1):
        from ab.org.allbinary.logic.io.file.FileUtil2 import FileUtil2
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return FileUtil2.getInstance().loadFileAsList(file, max, byteArray1)
# from java.io.InputStream import InputStream
# from java.io.OutputStream import OutputStream
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
# from org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
# from org.allbinary.logic.io.AbFileLocalInputStream import AbFileLocalInputStream
# from org.allbinary.logic.io.AbIOSystem import AbIOSystem
# from org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
# from org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from java.io.File import File
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _FileUtil_instance():
    return FileUtil()

lazy_static(FileUtil, "instance", _FileUtil_instance)

