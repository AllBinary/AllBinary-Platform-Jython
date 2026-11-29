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
# package org.allbinary.logic.io.path

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate


class AbPath(object):
    NETWORK_SEP = ":/"

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.commonSeps = CommonSeps.getInstance()
        self.abPathData = AbPathData.getInstance()
        self.abPathUtil = PathUtil.getInstance()
        self.EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        self.schema = self.EMPTY_STRING
        self.path = self.EMPTY_STRING
        self.nameP = self.EMPTY_STRING
        self.hasSchemaP = False
        self.numberOfSeps = 0
    

    @staticmethod
    def createAbPath():
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
            return AbPath(EMPTY_STRING, EMPTY_STRING)
        except Exception as ex:
            raise RuntimeError()
    

    def __init__(self, aPath, name):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        AbPath._init_fields(self)
        stringValidationUtil = StringValidationUtil.getInstance()
        if not (stringValidationUtil.isEmpty(aPath)):
            self.schema = self.getSchema(aPath)
            self.nameP = name
            self.path = self.abPathUtil.adjustEnd(self.abPathUtil.adjust(self.getPathFromPath(aPath)))
        else:
            self.init()
            if not (stringValidationUtil.isEmpty(name)):
                self.nameP = name
    

    def init(self):
        self.schema = self.EMPTY_STRING
        self.setPath(self.abPathData.SEPARATOR)
        self.nameP = self.EMPTY_STRING
    

    def getSchema(self, aPath):
        beginIndex = aPath.find(self.commonSeps.COLON)
        if beginIndex >= 0:
            self.hasSchemaP = True
            return aPath[0:beginIndex]
        self.hasSchemaP = False
        return self.EMPTY_STRING
    

    def hasSchema(self):
        return self.hasSchemaP
    

    # throws Exception
    def getPathFromPath(self, aPath):
        from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
        filePathData = FilePathData.getInstance()
        tempPath = aPath
        if not (java_predicate(self, "hasSchema")):
            tempPath = self.abPathUtil.adjustStart(tempPath)
        else:
            beginIndex = tempPath.find(self.commonSeps.COLON)
            if beginIndex >= 0:
                beginIndex += 1
                while tempPath[beginIndex] == self.abPathData.SEPARATORCHAR or tempPath[beginIndex] == filePathData.SEPARATORCHAR:
                    beginIndex += 1
                    self.numberOfSeps += 1
                    if self.numberOfSeps > 2:
                        raise Exception("Should Not Have More Than Two Seps")
                tempPath = tempPath[beginIndex:len(tempPath)]
        return tempPath
    

    def setName(self, name):
        self.nameP = name
    

    def getName(self):
        return self.nameP
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        if java_predicate(self, "hasSchema"):
            stringBuffer.append(self.schema)
            stringBuffer.append(AbPath.NETWORK_SEP)
        stringBuffer.append(self.getPath())
        stringBuffer.append(self.nameP)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def toFileSystemString(self):
        from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
        from ab.org.allbinary.logic.io.file.FilePathUtil import FilePathUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if java_predicate(self, "hasSchema"):
            filePathData = FilePathData.getInstance()
            stringBuffer = StringMaker()
            stringBuffer.append(self.schema)
            stringBuffer.append(self.commonSeps.COLON)
            stringBuffer.append(filePathData.PATH_START)
            stringBuffer.append(FilePathUtil.adjust(self.getPath()))
            stringBuffer.append(self.nameP)
            return unicode(stringBuffer)
        else:
            return unicode(FilePathUtil.adjust(self.getPath())) + self.nameP
    

    def getPath(self):
        return self.path
    

    def setPath(self, path):
        self.path = path
# from org.allbinary.logic.io.file.FilePathData import FilePathData
# from org.allbinary.logic.io.file.FilePathUtil import FilePathUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonSeps import CommonSeps
from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
from ab.org.allbinary.logic.io.path.PathUtil import PathUtil


