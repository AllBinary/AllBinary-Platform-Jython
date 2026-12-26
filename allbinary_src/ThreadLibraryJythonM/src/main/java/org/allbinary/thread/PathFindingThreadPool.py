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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.thread.ThreadPool import ThreadPool


#This is mainly for network communications.
@java_inherited_overloads
class PathFindingThreadPool(ThreadPool):
    instance = None
    

    @staticmethod
    def getInstance():
        return PathFindingThreadPool.instance
    

    @java_hints(poolName="str", numThreads="int", priority="int")
    def __init__(self, poolName, numThreads, priority):
        from ab.org.allbinary.thread.ThreadPool import ThreadPool
        super(PathFindingThreadPool, self).__init__(poolName, numThreads, ThreadPool.NORMAL_PRIORITY)
    

    @java_hints(task="PriorityRunnable")
    def runTaskWithPriority(self, task):
        java_super_call(super(PathFindingThreadPool, self), "runTaskWithPriority", task)
    

    @java_hints(task="object")
    def runTask(self, task):
        java_super_call(super(PathFindingThreadPool, self), "runTask", task)
    

    @java_hints(task="object")
    def startTask(self, task):
        pass
    

    @java_hints(task="object")
    def completedTask(self, task):
        pass


def _PathFindingThreadPool_instance():
    return PathFindingThreadPool("PathFinding", 1, 1)

lazy_static(PathFindingThreadPool, "instance", _PathFindingThreadPool_instance)

