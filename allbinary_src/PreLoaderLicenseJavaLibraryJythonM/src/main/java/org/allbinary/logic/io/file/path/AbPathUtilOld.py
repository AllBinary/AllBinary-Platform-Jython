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
    def getExtension_j1_1(self, abFilePath):
        from ab.org.allbinary.logic.io.path.AbFilePath import AbFilePath
        return self.getExtension(unicode(abFilePath))
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getExtension_j1_2(self, abPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return self.getExtension(unicode(abPath))
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getExtension_j1_3(self, filePath):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if len(filePath) < AbPathUtilOld.MIN:
            raise Exception("Could not be a file path since its less that 4 characters")
        beginIndex = len(filePath) - AbPathUtilOld.MIN
        extension = filePath[beginIndex + 1:]
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("FileExtension: " + extension, self, "getExtension()")
        return extension

    def getExtension(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbFilePath" for base in type(args[0]).__mro__)):
            return AbPathUtilOld.__dict__["getExtension_j1_1"].__get__(self, AbPathUtilOld)(*args)
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbPath" for base in type(args[0]).__mro__)):
            return AbPathUtilOld.__dict__["getExtension_j1_2"].__get__(self, AbPathUtilOld)(*args)
        if len(args) == 1:
            return AbPathUtilOld.__dict__["getExtension_j1_3"].__get__(self, AbPathUtilOld)(*args)
        implementation = AbPathUtilOld.__dict__.get("getExtension_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbPathUtilOld)(*args)
        return super(AbPathUtilOld, self).getExtension(*args)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getWithoutExtension_j1_1(self, abFilePath):
        from ab.org.allbinary.logic.io.path.AbFilePath import AbFilePath
        return self.getWithoutExtension(unicode(abFilePath))
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getWithoutExtension_j1_2(self, abPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return self.getWithoutExtension(unicode(abPath))
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getWithoutExtension_j1_3(self, filePath):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if len(filePath) < AbPathUtilOld.MIN:
            raise Exception("Could not be a file path since its less that 4 characters")
        endIndex = len(filePath) - AbPathUtilOld.MIN
        pathWithoutExtension = filePath[0:endIndex]
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("FileWithoutExtension: " + pathWithoutExtension, self, "getWithoutExtension()")
        return pathWithoutExtension

    def getWithoutExtension(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbFilePath" for base in type(args[0]).__mro__)):
            return AbPathUtilOld.__dict__["getWithoutExtension_j1_1"].__get__(self, AbPathUtilOld)(*args)
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbPath" for base in type(args[0]).__mro__)):
            return AbPathUtilOld.__dict__["getWithoutExtension_j1_2"].__get__(self, AbPathUtilOld)(*args)
        if len(args) == 1:
            return AbPathUtilOld.__dict__["getWithoutExtension_j1_3"].__get__(self, AbPathUtilOld)(*args)
        implementation = AbPathUtilOld.__dict__.get("getWithoutExtension_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbPathUtilOld)(*args)
        return super(AbPathUtilOld, self).getWithoutExtension(*args)
    

    def isValid(self, path):
        if self.isValidStart(path):
            if self.isValidEnd(path):
                return True
        return False
    

    def isValidStart(self, path):
        if path[0] == self.abPathData.SEPARATORCHAR:
            return True
        else:
            return False
    

    def isValidEnd(self, path):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        if StringValidationUtil.getInstance().isEmpty(path):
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
        if StringValidationUtil.getInstance().isEmpty(path):
            return self.abPathData.SEPARATOR
        if path.find("\\") >= 0:
            path = path.replace('\\', self.abPathData.SEPARATORCHAR)
        return path
    

    def getNameFromPath(self, categoryPath):
        with self._lock:
            return AbPathUtilOld.__dict__["_getNameFromPath_unlocked"].__get__(self, AbPathUtilOld)(categoryPath)

    def _getNameFromPath_unlocked(self, categoryPath):
        endIndex = categoryPath.rfind(self.abPathData.SEPARATOR)
        if endIndex < 0:
            endIndex = categoryPath.rfind(self.filePathData.SEPARATORCHAR)
        if endIndex < 0:
            return categoryPath
        if len(categoryPath) == endIndex + 1:
            categoryName = categoryPath[0:endIndex]
            return self.getNameFromPath(categoryName)
        else:
            categoryName = categoryPath[endIndex + 1:]
            return categoryName
    

    # throws Exception
    def removeNameFromPath(self, categoryPath):
        with self._lock:
            return AbPathUtilOld.__dict__["_removeNameFromPath_unlocked"].__get__(self, AbPathUtilOld)(categoryPath)

    def _removeNameFromPath_unlocked(self, categoryPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        endIndex = categoryPath.rfind(self.abPathData.SEPARATOR)
        if endIndex < 0:
            endIndex = categoryPath.rfind(self.filePathData.SEPARATORCHAR)
        if endIndex < 0:
            return AbPath.createAbPath()
        if len(categoryPath) == endIndex + 1:
            return self.removeNameFromPath(categoryPath[0:endIndex - 1])
        else:
            categoryName = categoryPath[0:endIndex]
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

