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
# package org.allbinary.debug

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.debug.DebugInterface import DebugInterface


class NoDebug(DebugInterface):
    SINGLETON = None
    

    @staticmethod
    def getInstance():
        return NoDebug.SINGLETON
    

    def start(self):
        pass
    

    def stop(self):
        pass
    

    def getMaxTime(self):
        return 10000
    

    def getStartTime(self):
        return 0
    

    def isRunning(self):
        return False


def _NoDebug_SINGLETON():
    return NoDebug()

lazy_static(NoDebug, "SINGLETON", _NoDebug_SINGLETON)

