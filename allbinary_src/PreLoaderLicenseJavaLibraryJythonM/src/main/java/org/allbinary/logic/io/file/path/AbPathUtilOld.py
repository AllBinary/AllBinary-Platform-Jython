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
# package org.allbinary.logic.io.file.path

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


#Used to correct user input for paths
class AbPathUtilOld(object):
    instance = None
    MIN = 4
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        self.logUtil = LogUtil.getInstance()
        self.abPathData = AbPathData.getInstance()
        self.filePathData = FilePathData.getInstance()
    

    @staticmethod
    def getInstance():
        return AbPathUtilOld.instance
    

    def __init__(self):
        AbPathUtilOld._init_fields(self)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(abFilePath="AbFilePath")
    def getExtension_j1_1(self, abFilePath):
        from ab.org.allbinary.logic.io.path.AbFilePath import AbFilePath
        return (getattr(self, "getExtension_j1_3", self.getExtension) if type(self).__name__ == "AbPathUtilOld" else self.getExtension)(unicode(abFilePath))
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(abPath="AbPath")
    def getExtension_j1_2(self, abPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return (getattr(self, "getExtension_j1_3", self.getExtension) if type(self).__name__ == "AbPathUtilOld" else self.getExtension)(unicode(abPath))
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(filePath="str")
    def getExtension_j1_3(self, filePath):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if len(filePath) < AbPathUtilOld.MIN:
            raise Exception("Could not be a file path since its less that 4 characters")
        beginIndex = (_jw if [_jw for _jw in (len(filePath) - AbPathUtilOld.MIN,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        extension = java_substring(filePath, (_jw if [_jw for _jw in (beginIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("FileExtension: " + (extension if extension is not None else "null"), self, "getExtension()")
        return extension

    def getExtension(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbFilePath" for base in type(args[0]).__mro__)):
            return AbPathUtilOld.__dict__["getExtension_j1_1"].__get__(self, AbPathUtilOld)(*args)
        if len(args) == 1 and True and (args[0] is None or isinstance(args[0], basestring)):
            return AbPathUtilOld.__dict__["getExtension_j1_3"].__get__(self, AbPathUtilOld)(*args)
        if len(args) == 1:
            return AbPathUtilOld.__dict__["getExtension_j1_2"].__get__(self, AbPathUtilOld)(*args)
        implementation = AbPathUtilOld.__dict__.get("getExtension_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbPathUtilOld)(*args)
        return super(AbPathUtilOld, self).getExtension(*args)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(abFilePath="AbFilePath")
    def getWithoutExtension_j1_1(self, abFilePath):
        from ab.org.allbinary.logic.io.path.AbFilePath import AbFilePath
        return (getattr(self, "getWithoutExtension_j1_3", self.getWithoutExtension) if type(self).__name__ == "AbPathUtilOld" else self.getWithoutExtension)(unicode(abFilePath))
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(abPath="AbPath")
    def getWithoutExtension_j1_2(self, abPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return (getattr(self, "getWithoutExtension_j1_3", self.getWithoutExtension) if type(self).__name__ == "AbPathUtilOld" else self.getWithoutExtension)(unicode(abPath))
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(filePath="str")
    def getWithoutExtension_j1_3(self, filePath):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if len(filePath) < AbPathUtilOld.MIN:
            raise Exception("Could not be a file path since its less that 4 characters")
        endIndex = (_jw if [_jw for _jw in (len(filePath) - AbPathUtilOld.MIN,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        pathWithoutExtension = java_substring(filePath, 0, endIndex)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("FileWithoutExtension: " + (pathWithoutExtension if pathWithoutExtension is not None else "null"), self, "getWithoutExtension()")
        return pathWithoutExtension

    def getWithoutExtension(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbFilePath" for base in type(args[0]).__mro__)):
            return AbPathUtilOld.__dict__["getWithoutExtension_j1_1"].__get__(self, AbPathUtilOld)(*args)
        if len(args) == 1 and True and (args[0] is None or isinstance(args[0], basestring)):
            return AbPathUtilOld.__dict__["getWithoutExtension_j1_3"].__get__(self, AbPathUtilOld)(*args)
        if len(args) == 1:
            return AbPathUtilOld.__dict__["getWithoutExtension_j1_2"].__get__(self, AbPathUtilOld)(*args)
        implementation = AbPathUtilOld.__dict__.get("getWithoutExtension_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbPathUtilOld)(*args)
        return super(AbPathUtilOld, self).getWithoutExtension(*args)
    

    @java_hints(path="str")
    def isValid(self, path):
        if self.isValidStart(path):
            if self.isValidEnd(path):
                return True
        return False
    

    @java_hints(path="str")
    def isValidStart(self, path):
        if path[0] == self.abPathData.SEPARATORCHAR:
            return True
        else:
            return False
    

    @java_hints(path="str")
    def isValidEnd(self, path):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        if StringValidationUtil.getInstance().isEmpty(path):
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
        if StringValidationUtil.getInstance().isEmpty(path):
            return self.abPathData.SEPARATOR
        if path.find("\\") >= 0:
            path = path.replace('\\', self.abPathData.SEPARATORCHAR)
        return path
    

    @java_hints(categoryPath="str")
    def getNameFromPath(self, categoryPath):
        with self._lock:
            return AbPathUtilOld.__dict__["_getNameFromPath_unlocked"].__get__(self, AbPathUtilOld)(categoryPath)

    @java_hints(categoryPath="str")
    def _getNameFromPath_unlocked(self, categoryPath):
        endIndex = categoryPath.rfind(self.abPathData.SEPARATOR)
        if endIndex < 0:
            endIndex = categoryPath.rfind(self.filePathData.SEPARATORCHAR)
        if endIndex < 0:
            return categoryPath
        if len(categoryPath) == (_jw if [_jw for _jw in (endIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            categoryName = java_substring(categoryPath, 0, endIndex)
            return self.getNameFromPath(categoryName)
        else:
            categoryName = java_substring(categoryPath, (_jw if [_jw for _jw in (endIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            return categoryName
    

    # throws Exception
    @java_hints(categoryPath="str")
    def removeNameFromPath(self, categoryPath):
        with self._lock:
            return AbPathUtilOld.__dict__["_removeNameFromPath_unlocked"].__get__(self, AbPathUtilOld)(categoryPath)

    @java_hints(categoryPath="str")
    def _removeNameFromPath_unlocked(self, categoryPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        endIndex = categoryPath.rfind(self.abPathData.SEPARATOR)
        if endIndex < 0:
            endIndex = categoryPath.rfind(self.filePathData.SEPARATORCHAR)
        if endIndex < 0:
            return AbPath.createAbPath()
        if len(categoryPath) == (_jw if [_jw for _jw in (endIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return self.removeNameFromPath(java_substring(categoryPath, 0, (_jw if [_jw for _jw in (endIndex - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        else:
            categoryName = java_substring(categoryPath, 0, endIndex)
            return AbPath(categoryName, StringUtil.getInstance().EMPTY_STRING)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.FilePathData import FilePathData
# from org.allbinary.logic.io.path.AbFilePath import AbFilePath
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _AbPathUtilOld_instance():
    return AbPathUtilOld()

lazy_static(AbPathUtilOld, "instance", _AbPathUtilOld_instance)

