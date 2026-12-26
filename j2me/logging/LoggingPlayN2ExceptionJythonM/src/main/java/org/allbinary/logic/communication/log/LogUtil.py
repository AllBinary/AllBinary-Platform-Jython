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
        self.LOG_SUCCESS = "org.allbinary: "
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return LogUtil.instance
    

    def __init__(self):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        LogUtil._init_fields(self)
    

    @java_hints(log="Log")
    def putL(self, log):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if log is None:
            return
        specialMessage = log.getSpecialMessage()
        anyType = log.getObject()
        functionName = log.getFunctionName()
        exception = log.getThrowable()
        self.put(specialMessage, anyType, functionName, exception)
    

    @java_hints(specialMessage="str", anyType="object", functionName="str")
    def putF(self, specialMessage, anyType, functionName):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.playn.core.PlayN import PlayN
        from ab.jsinterop.annotations.JsMethod import JsMethod
        className = PreLogUtil.getClassName(anyType)
        if className is None:
            className = CommonStrings.getInstance().EMPTY
        message = self.logFormatUtil.getS(className, functionName, specialMessage)
        playN = PlayN.getInstance()
        playN.log().debug((self.LOG_SUCCESS if self.LOG_SUCCESS is not None else "null") + (message if message is not None else "null"))
    

    @java_hints(specialMessage="str", className="str", functionName="str")
    def putFS(self, specialMessage, className, functionName):
        from ab.playn.core.PlayN import PlayN
        from ab.jsinterop.annotations.JsMethod import JsMethod
        message = self.logFormatUtil.getS(className, functionName, specialMessage)
        playN = PlayN.getInstance()
        playN.log().debug((self.LOG_SUCCESS if self.LOG_SUCCESS is not None else "null") + (message if message is not None else "null"))
    

    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="object")
    def put(self, specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.playn.core.PlayN import PlayN
        from ab.jsinterop.annotations.JsMethod import JsMethod
        className = PreLogUtil.getClassName(anyType)
        if className is None:
            className = CommonStrings.getInstance().EMPTY
        message = self.logFormatUtil.get(className, functionName, specialMessage, exception)
        playN = PlayN.getInstance()
        if exception is not None:
            playN.log().error((self.LOG_SUCCESS if self.LOG_SUCCESS is not None else "null") + (message if message is not None else "null"), exception)
        else:
            playN.log().debug((self.LOG_SUCCESS if self.LOG_SUCCESS is not None else "null") + (message if message is not None else "null"))
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.string.CommonStrings import CommonStrings
# from playn.core.PlayN import PlayN
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil


def _LogUtil_instance():
    return LogUtil()

lazy_static(LogUtil, "instance", _LogUtil_instance)

