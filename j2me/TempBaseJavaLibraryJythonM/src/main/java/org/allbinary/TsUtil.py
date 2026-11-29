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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import lazy_static


#TempBase
class TsUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return TsUtil.instance
    

    def longBitsToDouble(self, bits):
        return Double.longBitsToDouble(bits)
    

    def intBitsToFloat(self, bits):
        return Float.intBitsToFloat(bits)
    

    def hashCode(self, anyType):
        return hash(anyType)
    

    # throws InterruptedException
    def waitFor(self, any, timeoutMillis):
        anyType = any
        java_wait(anyType, timeoutMillis)
    

    def compareTo(self, a, b):
        return ((a > b) - (a < b))


def _TsUtil_instance():
    return TsUtil()

lazy_static(TsUtil, "instance", _TsUtil_instance)

