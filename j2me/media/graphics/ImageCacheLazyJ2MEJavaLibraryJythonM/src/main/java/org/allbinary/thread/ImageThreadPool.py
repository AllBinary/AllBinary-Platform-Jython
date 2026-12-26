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
# package org.allbinary.thread

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.thread.ThreadPool import ThreadPool


#This is mainly for network communications.
@java_inherited_overloads
class ImageThreadPool(ThreadPool):
    instance = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return ImageThreadPool.instance
    

    @java_hints(poolName="str", numThreads="int", priority="int")
    def __init__(self, poolName, numThreads, priority):
        ImageThreadPool._java_defaults(self)
        super(ImageThreadPool, self).__init__(poolName, numThreads, priority)
        ImageThreadPool._init_fields(self)
    

    @java_hints(task="object")
    def runTask(self, task):
        with self._lock:
            return ImageThreadPool.__dict__["_runTask_unlocked"].__get__(self, ImageThreadPool)(task)

    @java_hints(task="object")
    def _runTask_unlocked(self, task):
        java_super_call(super(ImageThreadPool, self), "runTask", task)
    

    @java_hints(task="object")
    def startTask(self, task):
        pass
    

    @java_hints(task="object")
    def completedTask(self, task):
        pass
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _ImageThreadPool_instance():
    from ab.org.allbinary.thread.ThreadPool import ThreadPool
    return ImageThreadPool("ImageLoader", 1, ThreadPool.NORMAL_PRIORITY)

lazy_static(ImageThreadPool, "instance", _ImageThreadPool_instance)

