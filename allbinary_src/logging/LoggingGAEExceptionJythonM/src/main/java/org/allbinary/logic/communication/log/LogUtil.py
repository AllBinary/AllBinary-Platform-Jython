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
        self.logger = Logger.getLogger(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(LogUtil))
        self.logFormatUtil = LogFormatUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return LogUtil.instance
    

    def __init__(self):
        LogUtil._init_fields(self)
    

    def init(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        PreLogUtil.put("Loggin Initialized", self, "init()")
    

    @java_hints(log="Log")
    def putL(self, log):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        exception = log.getThrowable()
        try:
            if exception is not None:
                specialMessage = log.getSpecialMessage()
                anyType = log.getObject()
                functionName = log.getFunctionName()
                className = CommonStrings.getInstance().EMPTY
                clazz = type(anyType)
                if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(clazz) is not None:
                    className = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(clazz)
                message = self.logFormatUtil.get(className, functionName, specialMessage, exception)
                self.logger.log(Level.INFO, message)
        except Exception as e:
            pass
    

    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="object")
    def put(self, specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            className = CommonStrings.getInstance().EMPTY
            clazz = type(anyType)
            if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(clazz) is not None:
                className = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(clazz)
            message = self.logFormatUtil.getS(className, functionName, specialMessage)
            if exception is not None:
                self.logger.log(Level.SEVERE, message, exception)
            else:
                self.logger.log(Level.INFO, message)
        except Exception as e:
            pass
# from java.util.logging.Level import Level
# from org.allbinary.logic.string.StringMaker import StringMaker
# from java.util.logging.Logger import Logger
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil


def _LogUtil_instance():
    return LogUtil()

lazy_static(LogUtil, "instance", _LogUtil_instance)

