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
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.debug.DebugInterface import DebugInterface


class AndroidDebug(DebugInterface):

    def _init_fields(self):
        self.startTime = 9223372036854775807
        self.running = False
        self.bufferSize = 32 * 1024 * 1024

    def __init__(self):
        AndroidDebug._init_fields(self)
    

    def start(self):
        from ab.android.os.Debug import Debug
        self.setStartTime(int(time.time() * 1000))
        Debug.startMethodTracing("trace", self.bufferSize)
        self.setRunning(True)
    

    def stop(self):
        from ab.android.os.Debug import Debug
        self.startTime = 9223372036854775807
        Debug.stopMethodTracing()
        self.setRunning(False)
    

    def getMaxTime(self):
        return 120000
    

    @java_hints(startTime="long")
    def setStartTime(self, startTime):
        self.startTime = startTime
    

    def getStartTime(self):
        return self.startTime
    

    @java_hints(running="bool")
    def setRunning(self, running):
        self.running = running
    

    def isRunning(self):
        return self.running
# from android.os.Debug import Debug


