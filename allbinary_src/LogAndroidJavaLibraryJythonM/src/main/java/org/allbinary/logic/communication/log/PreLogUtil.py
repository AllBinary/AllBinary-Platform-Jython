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


#ActualPlatform
class PreLogUtil(object):
    LABEL = "org.allbinary"
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(specialMessage="str", anyType="object", functionName="str")
    def put(specialMessage, anyType, functionName):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        PreLogUtil.putOE(specialMessage, anyType, functionName, NullUtil.getInstance().NULL_OBJECT)
    

    @staticmethod
    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="object")
    def putOE(specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        from ab.android.util.Log import Log
        className = PreLogUtil.LABEL
        actualClassName = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType))
        if actualClassName is not None:
            className = actualClassName
        message = LogFormatUtil.getInstance().get(className, functionName, specialMessage, exception)
        Log.i(PreLogUtil.LABEL, message)
    

    @staticmethod
    @java_hints(specialMessage="str", className="str", functionName="str")
    def putS(specialMessage, className, functionName):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        PreLogUtil.putSE(specialMessage, className, functionName, NullUtil.getInstance().NULL_OBJECT)
    

    @staticmethod
    @java_hints(specialMessage="str", className="str", functionName="str", exception="object")
    def putSE(specialMessage, className, functionName, exception):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        from ab.android.util.Log import Log
        message = LogFormatUtil.getInstance().get(className, functionName, specialMessage, exception)
        Log.i(className, message)
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
# from android.util.Log import Log


