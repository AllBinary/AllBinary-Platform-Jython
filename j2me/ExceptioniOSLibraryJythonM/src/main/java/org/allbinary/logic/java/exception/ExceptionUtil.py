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

    def _init_fields(self):
        self.PRETEND_EXCEPTION = Exception("Not Really An Exception")
        self.NONE = "No Stack Trace"
    

    @staticmethod
    def getInstance():
        return ExceptionUtil.instance
    

    def __init__(self):
        ExceptionUtil._init_fields(self)
    

    @java_hints(e="BaseException")
    def getStackTrace(self, e):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        if e is not None:
            bs = ByteArrayOutputStream()
            (lambda _jt: traceback.print_exception(type(_jt), _jt, None))(e)
            output = unicode(bs)
            if output is not None:
                return java_new_string(output)
        return self.NONE
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream


def _ExceptionUtil_instance():
    return ExceptionUtil()

lazy_static(ExceptionUtil, "instance", _ExceptionUtil_instance)

