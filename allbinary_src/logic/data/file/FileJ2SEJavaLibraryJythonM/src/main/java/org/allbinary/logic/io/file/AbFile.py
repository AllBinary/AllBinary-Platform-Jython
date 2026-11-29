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

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.io.file.AbFileInterface import AbFileInterface


class AbFile(AbFileInterface):
    NULL_FILE = None

    def _init_fields(self):
        if "file" not in vars(self): self.file = None
    

    # throws Exception
    @staticmethod
    def createAbFileWithChild(file, childPathName):
        from ab.java.io.File import File
        return AbFile(File(file.getFile(), childPathName))
    

    # throws Exception
    @staticmethod
    def createAbFile(filePath):
        from ab.java.io.File import File
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return AbFile(File(AbPath(filePath, StringUtil.getInstance().EMPTY_STRING).toFileSystemString()))
    

    # throws Exception
    @staticmethod
    def createAbFilePathAndName(filePath, fileName):
        from ab.java.io.File import File
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return AbFile(File(AbPath(filePath, StringUtil.getInstance().EMPTY_STRING).toFileSystemString(), fileName))
    

    @staticmethod
    def createAbFileFromAbPath(abPath):
        from ab.java.io.File import File
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbFile(File(abPath.toFileSystemString()))
    

    @staticmethod
    def createAbFileFromRawPath(filePath):
        from ab.java.io.File import File
        return AbFile(File(filePath))
    

    def __init__(self, file):
        from ab.java.io.File import File
        AbFile._init_fields(self)
        self.file = file
    

    def getFile(self):
        from ab.java.io.File import File
        return self.file
    

    def getName(self):
        return self.file.getName()
    

    def getParent(self):
        return self.file.getParent()
    

    def getParentFile(self):
        return self.file.getParentFile()
    

    def getPath(self):
        return self.file.getPath()
    

    def isAbsolute(self):
        return java_predicate(self.file, "isAbsolute")
    

    def getAbsolutePath(self):
        return self.file.getAbsolutePath()
    

    def getAbsoluteFile(self):
        return self.file.getAbsoluteFile()
    

    # throws IOException
    def getCanonicalPath(self):
        return self.file.getCanonicalPath()
    

    # throws IOException
    def getCanonicalFile(self):
        return self.file.getCanonicalFile()
    

    def toURI(self):
        return self.file.toURI()
    

    def canRead(self):
        return self.file.canRead()
    

    def canWrite(self):
        return self.file.canWrite()
    

    def exists(self):
        return self.file.exists()
    

    def isDirectory(self):
        return java_predicate(self.file, "isDirectory")
    

    def isFile(self):
        return java_predicate(self.file, "isFile")
    

    def isHidden(self):
        return java_predicate(self.file, "isHidden")
    

    def lastModified(self):
        return self.file.lastModified()
    

    def length(self):
        return self.file.length()
    

    # throws IOException
    def createNewFile(self):
        return self.file.createNewFile()
    

    # throws IOException
    def delete(self):
        return self.file.delete()
    

    def deleteOnExit(self):
        self.file.deleteOnExit()
    

    def list_(self):
        return self.file.list_()
    

    def listWithFilter(self, filter):
        from ab.java.io.FilenameFilter import FilenameFilter
        return self.file.list_(filter)
    

    def listFiles(self):
        return self.file.listFiles()
    

    def listFilesFileNameFilter(self, filter):
        from ab.java.io.FilenameFilter import FilenameFilter
        return self.file.listFiles(filter)
    

    def listFilesFileFilter(self, filter):
        return self.file.listFiles(filter)
    

    def mkdir(self):
        return self.file.mkdir()
    

    def mkdirs(self):
        return self.file.mkdirs()
    

    def renameTo(self, dest):
        return self.file.renameTo(dest.getFile())
    

    def setLastModified(self, time):
        return self.file.setLastModified(time)
    

    def setReadOnly(self):
        return self.file.setReadOnly()
    

    def setWritable_j2(self, writable, ownerOnly):
        return self.file.setExecutable(writable, ownerOnly)
    

    def setWritable_j1(self, writable):
        return self.file.setWritable(writable)

    def setWritable(self, *args):
        implementation = AbFile.__dict__.get("setWritable_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbFile)(*args)
        return super(AbFile, self).setWritable(*args)
    

    def setReadable_j2(self, readable, ownerOnly):
        return self.file.setReadable(readable, ownerOnly)
    

    def setReadable_j1(self, readable):
        return self.file.setReadable(readable)

    def setReadable(self, *args):
        implementation = AbFile.__dict__.get("setReadable_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbFile)(*args)
        return super(AbFile, self).setReadable(*args)
    

    def setExecutable_j2(self, executable, ownerOnly):
        return self.file.setExecutable(executable, ownerOnly)
    

    def setExecutable_j1(self, executable):
        return self.file.setExecutable(executable)

    def setExecutable(self, *args):
        implementation = AbFile.__dict__.get("setExecutable_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbFile)(*args)
        return super(AbFile, self).setExecutable(*args)
    

    def canExecute(self):
        return self.file.canExecute()
    

    def getTotalSpace(self):
        return self.file.getTotalSpace()
    

    def getFreeSpace(self):
        return self.file.getFreeSpace()
    

    def getUsableSpace(self):
        return self.file.getUsableSpace()
    

    def compareTo(self, pathname):
        from ab.java.io.File import File
        return self.file.compareTo(pathname)
    

    def equals(self, obj):
        from ab.org.allbinary.TsUtil import TsUtil
        return TsUtil.getInstance().equalsNotstring(self.file, obj)

    def __eq__(self, other):
        return self.equals(other)
    

    def hashCode(self):
        return hash(self.file)

    def __hash__(self):
        return self.hashCode()
    

    def toString(self):
        return unicode(self.file)

    def __str__(self):
        return self.toString()
# from java.io.File import File
# from java.io.FileFilter import FileFilter
# from java.io.FilenameFilter import FilenameFilter
# from java.io.IOException import IOException
# from java.net.URI import URI
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringUtil import StringUtil


def _AbFile_NULL_FILE():
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return AbFile.createAbFileFromRawPath(StringUtil.getInstance().EMPTY_STRING)

lazy_static(AbFile, "NULL_FILE", _AbFile_NULL_FILE)

