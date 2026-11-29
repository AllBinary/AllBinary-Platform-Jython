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
class AbPathData(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.EXTENSION_SEP = CommonSeps.getInstance().PERIOD
        self.SEPARATORCHAR = '/'
        self.SEPARATOR = CommonSeps.getInstance().FORWARD_SLASH
    

    @staticmethod
    def getInstance():
        return AbPathData.instance
    

    def __init__(self):
        AbPathData._init_fields(self)
    

    def getExtensionIndex(self, filePath):
        indexOfFileExtensionDelmiter = filePath.rfind(self.EXTENSION_SEP)
        indexOfLatDelimiter = filePath.rfind(self.SEPARATORCHAR)
        if indexOfFileExtensionDelmiter < 0:
            return -1
        if indexOfFileExtensionDelmiter < indexOfLatDelimiter:
            return -1
        return indexOfFileExtensionDelmiter
    

    def getExtensionWithDot(self, filePath):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        indexOfFileExtensionDelmiter = self.getExtensionIndex(filePath)
        extension = StringUtil.getInstance().EMPTY_STRING
        if indexOfFileExtensionDelmiter >= 0:
            extension = filePath[indexOfFileExtensionDelmiter:]
        return extension
    

    def getExtension(self, filePath):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        indexOfFileExtensionDelmiter = self.getExtensionIndex(filePath)
        extension = StringUtil.getInstance().EMPTY_STRING
        if indexOfFileExtensionDelmiter >= 0:
            extension = filePath[indexOfFileExtensionDelmiter + 1:]
        return extension
    

    def getNameFromPath(self, path):
        from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
        endIndex = path.rfind(self.SEPARATORCHAR)
        if endIndex < 0:
            endIndex = path.rfind(FilePathData.getInstance().SEPARATORCHAR)
        if endIndex < 0:
            return path
        if len(path) == endIndex + 1:
            categoryName = path[0:endIndex]
            return self.getNameFromPath(categoryName)
        else:
            categoryName = path[endIndex + 1:]
            return categoryName
    

    def removeNameFromPath(self, path):
        from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        endIndex = path.rfind(self.SEPARATORCHAR)
        if endIndex < 0:
            endIndex = path.rfind(FilePathData.getInstance().SEPARATORCHAR)
        if endIndex < 0:
            return StringUtil.getInstance().EMPTY_STRING
        if len(path) == endIndex + 1:
            return self.removeNameFromPath(path[0:endIndex - 1])
        else:
            pathWithoutName = path[0:endIndex]
            return pathWithoutName
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.io.file.FilePathData import FilePathData
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps


def _AbPathData_instance():
    return AbPathData()

lazy_static(AbPathData, "instance", _AbPathData_instance)

