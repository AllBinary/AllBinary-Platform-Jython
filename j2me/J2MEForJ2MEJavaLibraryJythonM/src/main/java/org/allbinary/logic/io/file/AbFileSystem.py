# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2026 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import lazy_static


#J2MEForJ2ME
class AbFileSystem(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        AbFileSystem._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AbFileSystem.instance
    

    def isDirectoryOrFile(self, path):
        return False
    

    def isDirectory(self, path):
        return False
    

    def getFilesAsStringArrayForPath(self, currentDirPath):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().getArrayInstance()
    

    def readAsString_j1(self, fileName):
        bytes = [0] * (1000000)
        return self.readAsString(fileName, bytes)
    

    def readAsString_j2(self, fileName, bytes):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING

    def readAsString(self, *args):
        implementation = AbFileSystem.__dict__.get("readAsString_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbFileSystem)(*args)
        return super(AbFileSystem, self).readAsString(*args)
    

    def close(self, closeable):
        from ab.java.io.InputStream import InputStream
        try:
            if closeable is not None:
                inputStream = (closeable)
                inputStream.close()
            return True
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CLOSE, e)
            return False
# from java.io.InputStream import InputStream
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _AbFileSystem_instance():
    return AbFileSystem()

lazy_static(AbFileSystem, "instance", _AbFileSystem_instance)

