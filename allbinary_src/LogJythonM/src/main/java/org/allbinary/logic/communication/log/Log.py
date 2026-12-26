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


class Log(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        self.logFormatUtil = LogFormatUtil.getInstance()
        if "specialMessage" not in vars(self): self.specialMessage = None
        if "anyType" not in vars(self): self.anyType = None
        if "functionName" not in vars(self): self.functionName = None
        if "exception" not in vars(self): self.exception = None
    

    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="object")
    def __init__(self, specialMessage, anyType, functionName, exception):
        Log._init_fields(self)
        self.specialMessage = specialMessage
        self.anyType = anyType
        self.functionName = functionName
        self.exception = exception
    

    def getSpecialMessage(self):
        return self.specialMessage
    

    def getObject(self):
        return self.anyType
    

    def getFunctionName(self):
        return self.functionName
    

    def getThrowable(self):
        return self.exception
    

    def toString(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        className = CommonStrings.getInstance().EMPTY
        clazz = type(self.anyType)
        if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(clazz) is not None:
            className = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(clazz)
        return self.logFormatUtil.get(className, self.functionName, self.specialMessage, self.exception)

    def __str__(self):
        return self.toString()
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil


