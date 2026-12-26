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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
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
    

    @java_hints(abFilePath="AbFilePath")
    def getExtensionWithAbFilePath(self, abFilePath):
        return self.abPathData.getExtension(unicode(abFilePath))
    

    @java_hints(abPath="AbPath")
    def getExtensionWithAbPath(self, abPath):
        return self.abPathData.getExtension(unicode(abPath))
    

    # throws Exception
    @java_hints(abFilePath="AbFilePath")
    def getWithoutExtensionWithAbFilePath(self, abFilePath):
        return self.getWithoutExtension(unicode(abFilePath))
    

    # throws Exception
    @java_hints(abPath="AbPath")
    def getWithoutExtensionWithAbPath(self, abPath):
        return self.getWithoutExtension(unicode(abPath))
    

    # throws Exception
    @java_hints(filePath="str")
    def getWithoutExtension(self, filePath):
        indexOfFileExtensionDelmiter = self.abPathData.getExtensionIndex(filePath)
        pathWithoutExtension = filePath
        if indexOfFileExtensionDelmiter >= 0:
            pathWithoutExtension = java_substring(filePath, 0, indexOfFileExtensionDelmiter)
        return pathWithoutExtension
    

    @java_hints(path="str")
    def isValid(self, path):
        if self.isValidStart(path):
            if self.isValidEnd(path):
                return True
        return False
    

    @java_hints(path="str")
    def isValidStart(self, path):
        if path[0] == self.abPathData.SEPARATORCHAR or path[0] == '.':
            return True
        else:
            return False
    

    @java_hints(path="str")
    def isValidEnd(self, path):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        stringValidationUtil = StringValidationUtil.getInstance()
        if stringValidationUtil.isEmpty(path):
            return False
        if path[(_jw if [_jw for _jw in (len(path) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)] == self.abPathData.SEPARATORCHAR:
            return True
        else:
            return False
    

    @java_hints(path="str")
    def adjustStart(self, path):
        if not (self.isValidStart(path)):
            path = (self.abPathData.SEPARATOR if self.abPathData.SEPARATOR is not None else "null") + (path if path is not None else "null")
        return path
    

    @java_hints(path="str")
    def adjustEnd(self, path):
        if not (self.isValidEnd(path)):
            path = (path if path is not None else "null") + (self.abPathData.SEPARATOR if self.abPathData.SEPARATOR is not None else "null")
        return path
    

    @java_hints(path="str")
    def adjust(self, path):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        stringValidationUtil = StringValidationUtil.getInstance()
        if stringValidationUtil.isEmpty(path):
            return self.abPathData.SEPARATOR
        if path.find("\\") >= 0:
            path = path.replace('\\', self.abPathData.SEPARATORCHAR)
        return path
    

    # throws Exception
    @java_hints(path="str")
    def removeNameFromPath(self, path):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        endIndex = path.rfind(self.abPathData.SEPARATOR)
        if endIndex < 0:
            endIndex = path.rfind(self.filePathData.SEPARATORCHAR)
        if endIndex < 0:
            return AbPath.createAbPath()
        if len(path) == (_jw if [_jw for _jw in (endIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return self.removeNameFromPath(java_substring(path, 0, (_jw if [_jw for _jw in (endIndex - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        else:
            pathWithoutName = java_substring(path, 0, endIndex)
            return AbPath(pathWithoutName, StringUtil.getInstance().EMPTY_STRING)
# from org.allbinary.logic.io.file.FilePathData import FilePathData
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
from ab.org.allbinary.logic.io.path.AbPathData import AbPathData


def _PathUtil_instance():
    return PathUtil()

lazy_static(PathUtil, "instance", _PathUtil_instance)

