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
# package org.allbinary.logic.communication.log

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class LogUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return LogUtil.instance
    

    def __init__(self):
        pass
    

    def putL(self, log):
        specialMessage = log.getSpecialMessage()
        anyType = log.getObject()
        functionName = log.getFunctionName()
        exception = log.getThrowable()
        self.put(specialMessage, anyType, functionName, exception)
    

    def putF(self, specialMessage, anyType, functionName):
        from ab.org.allbinary.log.FileLog import FileLog
        FileLog.put(specialMessage, anyType, functionName)
    

    def putFS(self, specialMessage, className, functionName):
        from ab.org.allbinary.log.FileLog import FileLog
        FileLog.put(specialMessage, className, functionName)
    

    def put(self, specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.log.FileLog import FileLog
        FileLog.put(specialMessage, anyType, functionName, exception)
# from org.allbinary.log.FileLog import FileLog
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker


def _LogUtil_instance():
    return LogUtil()

lazy_static(LogUtil, "instance", _LogUtil_instance)

