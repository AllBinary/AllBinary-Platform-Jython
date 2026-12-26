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


#ActualPlatform
class PreLogUtil(object):
    LOG_SUCCESS = "org.allbinary: "
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(specialMessage="str", anyType="object", functionName="str")
    def put(specialMessage, anyType, functionName):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.playn.core.PlayN import PlayN
        className = PreLogUtil.getClassName(anyType)
        if className is None:
            className = CommonStrings.getInstance().EMPTY
        className = unicode(StringMaker().append(className).append(CommonSeps.getInstance().FORWARD_SLASH).append(StringUtil.getInstance().toString(anyType)))
        message = LogFormatUtil.getInstance().getS(className, functionName, specialMessage)
        PlayN.getInstance().log().debug((PreLogUtil.LOG_SUCCESS if PreLogUtil.LOG_SUCCESS is not None else "null") + (message if message is not None else "null"))
    

    @staticmethod
    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="object")
    def putOE(specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.playn.core.PlayN import PlayN
        className = PreLogUtil.getClassName(anyType)
        if className is None:
            className = CommonStrings.getInstance().EMPTY
        className = unicode(StringMaker().append(className).append(CommonSeps.getInstance().FORWARD_SLASH).append(StringUtil.getInstance().toString(anyType)))
        message = LogFormatUtil.getInstance().get(className, functionName, specialMessage, exception)
        PlayN.getInstance().log().error((PreLogUtil.LOG_SUCCESS if PreLogUtil.LOG_SUCCESS is not None else "null") + (message if message is not None else "null"), exception)
    

    @staticmethod
    @java_hints(specialMessage="str", className="str", functionName="str")
    def putS(specialMessage, className, functionName):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        from ab.playn.core.PlayN import PlayN
        message = LogFormatUtil.getInstance().getS(className, functionName, specialMessage)
        PlayN.getInstance().log().debug((PreLogUtil.LOG_SUCCESS if PreLogUtil.LOG_SUCCESS is not None else "null") + (message if message is not None else "null"))
    

    @staticmethod
    @java_hints(specialMessage="str", className="str", functionName="str", exception="object")
    def putSE(specialMessage, className, functionName, exception):
        from ab.org.allbinary.logic.communication.log.LogFormatUtil import LogFormatUtil
        from ab.playn.core.PlayN import PlayN
        message = LogFormatUtil.getInstance().get(className, functionName, specialMessage, exception)
        PlayN.getInstance().log().error((PreLogUtil.LOG_SUCCESS if PreLogUtil.LOG_SUCCESS is not None else "null") + (message if message is not None else "null"), exception)
    

    @staticmethod
    @java_hints(anyType="object")
    def getClassName(anyType):
        raise NotImplementedError("UnsupportedOperationException: native method PreLogUtil.getClassName has a parameter or result type the Python JNI runtime does not pass")
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from playn.core.PlayN import PlayN


