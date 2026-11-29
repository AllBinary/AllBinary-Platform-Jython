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

from ab.java.lang.JavaRuntimeStatic import lazy_static


#Used to correct user input for paths
class PathUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
        self.abPathData = AbPathData.getInstance()
        self.filePathData = FilePathData.getInstance()
    

    @staticmethod
    def getInstance():
        return PathUtil.instance
    

    def __init__(self):
        PathUtil._init_fields(self)
    

    def getExtensionWithAbFilePath(self, abFilePath):
        return self.abPathData.getExtension(unicode(abFilePath))
    

    def getExtensionWithAbPath(self, abPath):
        return self.abPathData.getExtension(unicode(abPath))
    

    # throws Exception
    def getWithoutExtensionWithAbFilePath(self, abFilePath):
        return self.getWithoutExtension(unicode(abFilePath))
    

    # throws Exception
    def getWithoutExtensionWithAbPath(self, abPath):
        return self.getWithoutExtension(unicode(abPath))
    

    # throws Exception
    def getWithoutExtension(self, filePath):
        indexOfFileExtensionDelmiter = self.abPathData.getExtensionIndex(filePath)
        pathWithoutExtension = filePath
        if indexOfFileExtensionDelmiter >= 0:
            pathWithoutExtension = filePath[0:indexOfFileExtensionDelmiter]
        return pathWithoutExtension
    

    def isValid(self, path):
        if self.isValidStart(path):
            if self.isValidEnd(path):
                return True
        return False
    

    def isValidStart(self, path):
        if path[0] == self.abPathData.SEPARATORCHAR or path[0] == '.':
            return True
        else:
            return False
    

    def isValidEnd(self, path):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        stringValidationUtil = StringValidationUtil.getInstance()
        if stringValidationUtil.isEmpty(path):
            return False
        if path[len(path) - 1] == self.abPathData.SEPARATORCHAR:
            return True
        else:
            return False
    

    def adjustStart(self, path):
        if not (self.isValidStart(path)):
            path = unicode(self.abPathData.SEPARATOR) + path
        return path
    

    def adjustEnd(self, path):
        if not (self.isValidEnd(path)):
            path = path + unicode(self.abPathData.SEPARATOR)
        return path
    

    def adjust(self, path):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        stringValidationUtil = StringValidationUtil.getInstance()
        if stringValidationUtil.isEmpty(path):
            return self.abPathData.SEPARATOR
        if path.find("\\") >= 0:
            path = path.replace('\\', self.abPathData.SEPARATORCHAR)
        return path
    

    # throws Exception
    def removeNameFromPath(self, path):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        endIndex = path.rfind(self.abPathData.SEPARATOR)
        if endIndex < 0:
            endIndex = path.rfind(self.filePathData.SEPARATORCHAR)
        if endIndex < 0:
            return AbPath.createAbPath()
        if len(path) == endIndex + 1:
            return self.removeNameFromPath(path[0:endIndex - 1])
        else:
            pathWithoutName = path[0:endIndex]
            return AbPath(pathWithoutName, StringUtil.getInstance().EMPTY_STRING)
# from org.allbinary.logic.io.file.FilePathData import FilePathData
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
from ab.org.allbinary.logic.io.path.AbPathData import AbPathData


def _PathUtil_instance():
    return PathUtil()

lazy_static(PathUtil, "instance", _PathUtil_instance)

