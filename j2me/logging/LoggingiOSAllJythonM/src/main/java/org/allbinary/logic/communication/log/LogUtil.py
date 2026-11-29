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

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class LogUtil(object):
    instance = None
    LOG_SUCCESS = "org.allbinary: "

    def _init_fields(self):
        self.logFormatUtil = LogFormatUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return LogUtil.instance
    

    def __init__(self):
        LogUtil._init_fields(self)
    

    def putL(self, log):
        specialMessage = log.getSpecialMessage()
        anyType = log.getObject()
        functionName = log.getFunctionName()
        exception = log.getThrowable()
        self.put(specialMessage, anyType, functionName, exception)
    

    def putF(self, specialMessage, anyType, functionName):
        from ab.org.allbinary.logic.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        className = CommonStrings.getInstance().EMPTY
        if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType)) is not None:
            className = unicode(unicode(StringMaker().append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType))).append(CommonSeps.getInstance().COLON).append(format(TsUtil.getInstance().hashCode(anyType), "x"))))
        message = self.logFormatUtil.getS(className, functionName, specialMessage)
        print(LogUtil.LOG_SUCCESS, end="")
        print(message)
    

    def putFS(self, specialMessage, className, functionName):
        from ab.org.allbinary.logic.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        className = unicode(unicode(StringMaker().append(className).append(CommonSeps.getInstance().COLON).append(format(TsUtil.getInstance().hashCode(self.anyType), "x"))))
        message = self.logFormatUtil.getS(className, functionName, specialMessage)
        print(LogUtil.LOG_SUCCESS, end="")
        print(message)
    

    def put(self, specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.logic.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        className = CommonStrings.getInstance().EMPTY
        if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType)) is not None:
            className = unicode(unicode(StringMaker().append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType))).append(CommonSeps.getInstance().COLON).append(format(TsUtil.getInstance().hashCode(anyType), "x"))))
        message = self.logFormatUtil.get(className, functionName, specialMessage, exception)
        print(LogUtil.LOG_SUCCESS, end="")
        print(message)
# from org.allbinary.logic.TsUtil import TsUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil


def _LogUtil_instance():
    return LogUtil()

lazy_static(LogUtil, "instance", _LogUtil_instance)

