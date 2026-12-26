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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class LogUtil(object):
    instance = None

    def _init_fields(self):
        self.logFormatUtil = LogFormatUtil.getInstance()
        self.LOG_SUCCESS = "org.allbinary: "
    

    @staticmethod
    def getInstance():
        return LogUtil.instance
    

    def __init__(self):
        LogUtil._init_fields(self)
    

    @java_hints(log="Log")
    def putL(self, log):
        specialMessage = log.getSpecialMessage()
        anyType = log.getObject()
        functionName = log.getFunctionName()
        exception = log.getThrowable()
        self.put(specialMessage, anyType, functionName, exception)
    

    @java_hints(specialMessage="str", anyType="object", functionName="str")
    def putF(self, specialMessage, anyType, functionName):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        className = CommonStrings.getInstance().EMPTY
        if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType)) is not None:
            className = java_new_string(unicode(StringMaker().append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType))).append(CommonSeps.getInstance().COLON).append(format((TsUtil.getInstance().hashCode(anyType)) & 0xFFFFFFFF, "x"))))
        message = self.logFormatUtil.getS(className, functionName, specialMessage)
        print((self.LOG_SUCCESS if self.LOG_SUCCESS is not None else "null"), end="")
        print((message if message is not None else "null"))
    

    @java_hints(specialMessage="str", className="str", functionName="str")
    def putFS(self, specialMessage, className, functionName):
        message = self.logFormatUtil.getS(className, functionName, specialMessage)
        print((self.LOG_SUCCESS if self.LOG_SUCCESS is not None else "null"), end="")
        print((message if message is not None else "null"))
    

    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="object")
    def put(self, specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        className = CommonStrings.getInstance().EMPTY
        if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType)) is not None:
            hashCodeValue = TsUtil.getInstance().hashCode(anyType)
            hexString = format((hashCodeValue) & 0xFFFFFFFF, "x")
            className = java_new_string(unicode(StringMaker().append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType))).append(CommonSeps.getInstance().COLON).append(hexString)))
        message = self.logFormatUtil.get(className, functionName, specialMessage, exception)
        print((self.LOG_SUCCESS if self.LOG_SUCCESS is not None else "null"), end="")
        print((message if message is not None else "null"))
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil


def _LogUtil_instance():
    return LogUtil()

lazy_static(LogUtil, "instance", _LogUtil_instance)

