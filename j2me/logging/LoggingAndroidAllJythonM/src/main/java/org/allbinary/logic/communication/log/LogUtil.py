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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class LogUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.commonSeps = CommonSeps.getInstance()
        self.logFormatUtil = LogFormatUtil.getInstance()
        self.LABEL = "org.allbinary"
    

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
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.put(specialMessage, anyType, functionName, NullUtil.getInstance().NULL_OBJECT)
    

    @java_hints(specialMessage="str", string="str", functionName="str")
    def putFS(self, specialMessage, string, functionName):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.putS(specialMessage, string, functionName, NullUtil.getInstance().NULL_OBJECT)
    

    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="object")
    def put(self, specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        className = self.LABEL
        className = java_new_string(unicode(StringMaker().append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType))).append(self.commonSeps.COLON).append(format((TsUtil.getInstance().hashCode(anyType)) & 0xFFFFFFFF, "x"))))
        message = self.logFormatUtil.get(className, functionName, specialMessage, exception)
        android.util.Log.i(self.LABEL, message)
    

    @java_hints(specialMessage="str", string="str", functionName="str", exception="object")
    def putS(self, specialMessage, string, functionName, exception):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        className = self.LABEL
        className = java_new_string(unicode(StringMaker().append(string).append(self.commonSeps.COLON).append(format((TsUtil.getInstance().hashCode(string)) & 0xFFFFFFFF, "x"))))
        message = self.logFormatUtil.get(className, functionName, specialMessage, exception)
        android.util.Log.i(self.LABEL, message)
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil


def _LogUtil_instance():
    return LogUtil()

lazy_static(LogUtil, "instance", _LogUtil_instance)

