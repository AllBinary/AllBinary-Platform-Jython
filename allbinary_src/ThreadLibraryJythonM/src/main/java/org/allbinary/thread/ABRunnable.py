# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.thread

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.org.allbinary.thread.RunnableInterface import RunnableInterface


class ABRunnable(RunnableInterface):
    _lock = threading.RLock()

    def _init_fields(self):
        self.running = False

    def __init__(self):
        ABRunnable._init_fields(self)
    

    @java_hints(thread="JavaThread")
    def setThread(self, thread):
        pass
    

    def isRunning(self):
        with self._lock:
            return ABRunnable.__dict__["_isRunning_unlocked"].__get__(self, ABRunnable)()

    def _isRunning_unlocked(self):
        return self.running
    

    @java_hints(running="bool")
    def setRunning(self, running):
        with self._lock:
            return ABRunnable.__dict__["_setRunning_unlocked"].__get__(self, ABRunnable)(running)

    @java_hints(running="bool")
    def _setRunning_unlocked(self, running):
        self.running = running
    

    def run(self):
        pass
    

    def getType(self):
        return -1


