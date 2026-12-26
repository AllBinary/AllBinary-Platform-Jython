# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaBoxes import Float
from ab.java.lang.JavaBoxes import Double
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


#TempBase
class TsUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return TsUtil.instance
    

    @java_hints(bits="long")
    def longBitsToDouble(self, bits):
        return Double.longBitsToDouble(bits)
    

    @java_hints(bits="int")
    def intBitsToFloat(self, bits):
        return Float.intBitsToFloat(bits)
    

    @java_hints(anyType="object")
    def hashCode(self, anyType):
        return hash(anyType)
    

    # throws InterruptedException
    @java_hints(any="object", timeoutMillis="long")
    def waitFor(self, any, timeoutMillis):
        anyType = any
        java_wait(anyType, timeoutMillis)
    

    @java_hints(a="str", b="str")
    def compareTo(self, a, b):
        return java_compare_to(a, b)


def _TsUtil_instance():
    return TsUtil()

lazy_static(TsUtil, "instance", _TsUtil_instance)

