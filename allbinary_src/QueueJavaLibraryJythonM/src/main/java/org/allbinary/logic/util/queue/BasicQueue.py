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
# package org.allbinary.logic.util.queue

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading


class BasicQueue(object):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.lockObject = object()
        self.queueVector = BasicArrayListD()
    

    def __init__(self):
        BasicQueue._init_fields(self)
    

    # throws Exception
    @java_hints(anyType="object")
    def offer(self, anyType):
        with java_monitor(self.lockObject):
            self.queueVector.add(anyType)
            return True
    

    @java_hints(anyType="object")
    def remove(self, anyType):
        with java_monitor(self.lockObject):
            self.queueVector.remove(anyType)
    

    def removeLast(self):
        with java_monitor(self.lockObject):
            anyType = self.queueVector.get((_jw if [_jw for _jw in (self.queueVector.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            self.queueVector.remove(anyType)
            return anyType
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


