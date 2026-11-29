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
# package org.allbinary.thread

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.thread.ABRunnable import ABRunnable


@java_inherited_overloads
class NullABRunnable(ABRunnable):
    instance = None
    _lock = threading.RLock()

    def __init__(self):
        super(NullABRunnable, self).__init__()
    

    @staticmethod
    def getInstance():
        return NullABRunnable.instance
    

    def isRunning(self):
        with self._lock:
            return NullABRunnable.__dict__["_isRunning_unlocked"].__get__(self, NullABRunnable)()

    def _isRunning_unlocked(self):
        return False


def _NullABRunnable_instance():
    return NullABRunnable()

lazy_static(NullABRunnable, "instance", _NullABRunnable_instance)

