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
# package org.allbinary.logic.java.exception

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import traceback
from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class ExceptionUtil(object):
    instance = None
    PRETEND_EXCEPTION = None

    def _init_fields(self):
        self.NONE = "No Stack Trace"
    

    @staticmethod
    def getInstance():
        return ExceptionUtil.instance
    

    def __init__(self):
        ExceptionUtil._init_fields(self)
    

    @java_hints(e="BaseException")
    def getStackTrace(self, e):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.PrintStream import PrintStream
        if e is not None:
            byteArrayOutputStream = ByteArrayOutputStream()
            printStream = PrintStream(byteArrayOutputStream)
            printStream.print("".join((lambda _jt: traceback.format_exception(type(_jt), _jt, __import__('sys').exc_info()[2] if __import__('sys').exc_info()[1] is _jt else None))(e)))
            output = unicode(byteArrayOutputStream)
            return java_new_string(output)
        return self.NONE
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.PrintStream import PrintStream


def _ExceptionUtil_instance():
    return ExceptionUtil()

lazy_static(ExceptionUtil, "instance", _ExceptionUtil_instance)

def _ExceptionUtil_PRETEND_EXCEPTION():
    return Exception("Not Really An Exception")

lazy_static(ExceptionUtil, "PRETEND_EXCEPTION", _ExceptionUtil_PRETEND_EXCEPTION)

