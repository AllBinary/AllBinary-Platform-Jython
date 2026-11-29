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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.thread.ThreadPool import ThreadPool


#This is mainly for network communications.
@java_inherited_overloads
class PathFindingThreadPool(ThreadPool):
    instance = None
    

    @staticmethod
    def getInstance():
        return PathFindingThreadPool.instance
    

    def __init__(self, poolName, numThreads, priority):
        from ab.org.allbinary.thread.ThreadPool import ThreadPool
        super(PathFindingThreadPool, self).__init__(poolName, numThreads, ThreadPool.NORMAL_PRIORITY)
    

    def runTaskWithPriority(self, task):
        java_super_call(super(PathFindingThreadPool, self), "runTaskWithPriority", task)
    

    def runTask(self, task):
        java_super_call(super(PathFindingThreadPool, self), "runTask", task)
    

    def startTask(self, task):
        pass
    

    def completedTask(self, task):
        pass


def _PathFindingThreadPool_instance():
    return PathFindingThreadPool("PathFinding", 1, 1)

lazy_static(PathFindingThreadPool, "instance", _PathFindingThreadPool_instance)

