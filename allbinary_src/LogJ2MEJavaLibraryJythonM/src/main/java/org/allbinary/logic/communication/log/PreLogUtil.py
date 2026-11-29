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


#ActualPlatform
class PreLogUtil(object):
    LOG_SUCCESS = "org.allbinary: "
    

    def __init__(self):
        pass
    

    @staticmethod
    def put(specialMessage, anyType, functionName):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        PreLogUtil.putOE(specialMessage, anyType, functionName, NullUtil.getInstance().NULL_OBJECT)
    

    @staticmethod
    def putOE(specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        className = CommonStrings.getInstance().EMPTY
        if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType)) is not None:
            className = unicode(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType)))
        message = LogFormatUtil.getInstance().get(className, functionName, specialMessage, exception)
        print(PreLogUtil.LOG_SUCCESS, end="")
        print(message)
    

    @staticmethod
    def putS(specialMessage, className, functionName):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        PreLogUtil.putSE(specialMessage, className, functionName, NullUtil.getInstance().NULL_OBJECT)
    

    @staticmethod
    def putSE(specialMessage, className, functionName, exception):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        message = LogFormatUtil.getInstance().get(className, functionName, specialMessage, exception)
        print(PreLogUtil.LOG_SUCCESS, end="")
        print(message)
    

    @staticmethod
    def getClassName(anyType):
        return __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType))
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings


