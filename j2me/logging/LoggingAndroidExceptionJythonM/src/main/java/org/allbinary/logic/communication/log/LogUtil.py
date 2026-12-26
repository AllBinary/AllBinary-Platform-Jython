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
from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class LogUtil(object):
    instance = None

    def _init_fields(self):
        self.logFormatUtil = LogFormatUtil.getInstance()
        self.LABEL = "org.allbinary"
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
        if log is not None:
            self.put(specialMessage, anyType, functionName, exception)
    

    @java_hints(specialMessage="str", anyType="object", functionName="str")
    def putF(self, specialMessage, anyType, functionName):
        pass
    

    @java_hints(specialMessage="str", className="str", functionName="str")
    def putFS(self, specialMessage, className, functionName):
        pass
    

    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="object")
    def put(self, specialMessage, anyType, functionName, exception):
        className = self.LABEL
        className = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType))
        message = self.logFormatUtil.get(className, functionName, specialMessage, exception)
        android.util.Log.i(self.LABEL, (self.LOG_SUCCESS if self.LOG_SUCCESS is not None else "null") + (message if message is not None else "null"))
from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil


def _LogUtil_instance():
    return LogUtil()

lazy_static(LogUtil, "instance", _LogUtil_instance)

