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


#NoPlatform
class LogFormatUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return LogFormatUtil.instance
    

    def __init__(self):
        pass
    

    @java_hints(className="str", functionName="str", specialMessage="str", exception="object")
    def get(self, className, functionName, specialMessage, exception):
        raise RuntimeError()
    

    @java_hints(className="str", functionName="str", specialMessage="str")
    def getS(self, className, functionName, specialMessage):
        raise RuntimeError()
    

    @java_hints(exception="object")
    def getO(self, exception):
        raise RuntimeError()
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

