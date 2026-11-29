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
class LogFormatUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.java.exception.ExceptionUtil import ExceptionUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.time.TimeStampUtil import TimeStampUtil
        self.timeStampUtil = TimeStampUtil.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.NONE = "None"
        self.LOG_ERROR = "\nLog-Error: "
        self.EMPTY = "Empty"
        self.STACK_TRACE = "\nStack Trace: "
        self.TIME = "Time: "
        self.CLASS_NAME = self.commonSeps.SPACE
        self.FUNCTION_CALL = CommonLabels.getInstance().COLON_SEP
        self.SPECIAL_MESSAGE = "> "
        self.stringUtil = StringUtil.getInstance()
        self.exceptionUtil = ExceptionUtil.getInstance()
        self.nullUtil = NullUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return LogFormatUtil.instance
    

    def __init__(self):
        LogFormatUtil._init_fields(self)
    

    def get(self, className, functionName, specialMessage, exception):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = self.getF(className, functionName)
        stringBuffer.append(self.getO(exception))
        stringBuffer.append(self.SPECIAL_MESSAGE)
        stringBuffer.append(specialMessage)
        stringBuffer.append(self.commonSeps.NEW_LINE)
        return unicode(stringBuffer)
    

    def getS(self, className, functionName, specialMessage):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = self.getF(className, functionName)
        stringBuffer.append(self.SPECIAL_MESSAGE)
        stringBuffer.append(specialMessage)
        stringBuffer.append(self.commonSeps.NEW_LINE)
        return unicode(stringBuffer)
    

    def getF(self, className, functionName):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if functionName is None:
            functionName = self.NONE
        stringBuffer = StringMaker()
        stringBuffer.append(self.TIME)
        stringBuffer.append(self.timeStampUtil.getAsString())
        stringBuffer.append(self.CLASS_NAME)
        stringBuffer.append(className)
        stringBuffer.append(self.FUNCTION_CALL)
        stringBuffer.append(functionName)
        return stringBuffer
    

    def getO(self, exception):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if exception != self.nullUtil.NULL_OBJECT:
            stringBuffer = StringMaker()
            stringBuffer.append(self.LOG_ERROR)
            exceptionAsString = unicode(exception)
            if exceptionAsString is not None:
                stringBuffer.append(exceptionAsString)
            else:
                stringBuffer.append(self.EMPTY)
            stringBuffer.append(self.STACK_TRACE)
            if exception != self.nullUtil.NULL_OBJECT:
                stringBuffer.append(self.exceptionUtil.getStackTrace(exception))
            else:
                stringBuffer.append(self.stringUtil.NULL_STRING)
            return unicode(stringBuffer)
        else:
            return StringUtil.getInstance().EMPTY_STRING
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.java.exception.ExceptionUtil import ExceptionUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.time.TimeStampUtil import TimeStampUtil


def _LogFormatUtil_instance():
    return LogFormatUtil()

lazy_static(LogFormatUtil, "instance", _LogFormatUtil_instance)

