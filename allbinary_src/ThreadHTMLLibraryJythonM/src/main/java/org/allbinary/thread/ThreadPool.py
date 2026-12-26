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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading


class ThreadPool(object):
    NORMAL_PRIORITY = 5
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.NULL_RUNNABLE = NullRunnable.getInstance()
        self.threadPoolStrings = ThreadPoolStrings.getInstance()
        self.threadObjectUtil = ThreadObjectUtil.getInstance()
        if "isAlive" not in vars(self): self.isAlive = False
        self.taskQueue = BasicArrayListD()
        if "numThreads" not in vars(self): self.numThreads = 0
        if "runningTask" not in vars(self): self.runningTask = False
        self.currentPriorityRunnable = self.threadObjectUtil.NULL_PRIORITY_RUNNABLE
    

    @java_hints(poolName="str", numThreads="int", priority="int")
    def __init__(self, poolName, numThreads, priority):
        ThreadPool._init_fields(self)
    

    # throws Exception
    def runAPriorityTask(self):
        if not (java_predicate(self.currentPriorityRunnable, "isDone")):
            self.currentPriorityRunnable.run()
        else:
            runnable = self.getTask()
            if runnable is self.NULL_RUNNABLE:
                return
            self.currentPriorityRunnable = runnable
            if not (self.currentPriorityRunnable is self.threadObjectUtil.NULL_PRIORITY_RUNNABLE):
                self.currentPriorityRunnable.reset()
                self.currentPriorityRunnable.run()
    

    # throws Exception
    def runATask(self):
        runnable = self.getTask()
        if runnable is not None:
            runnable.run()
    

    def init(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        if not (self.isAlive):
            self.isAlive = True
            self.taskQueue = BasicArrayListD()
    

    @java_hints(task="PriorityRunnable")
    def runTaskWithPriority(self, task):
        with self._lock:
            return ThreadPool.__dict__["_runTaskWithPriority_unlocked"].__get__(self, ThreadPool)(task)

    @java_hints(task="PriorityRunnable")
    def _runTaskWithPriority_unlocked(self, task):
        if not (self.isAlive):
            self.init()
        if task is not None:
            size = self.taskQueue.size()
            runnable = None
            lowerPriorityRunnable = self.threadObjectUtil.NULL_PRIORITY_RUNNABLE
            for index in range(0, size):
                runnable = self.taskQueue.get(index)
                if runnable.getPriority() > task.getPriority():
                    lowerPriorityRunnable = runnable
                    break
            if lowerPriorityRunnable is self.threadObjectUtil.NULL_PRIORITY_RUNNABLE:
                self.taskQueue.add(task)
            else:
                index = self.taskQueue.indexOf(lowerPriorityRunnable)
                self.taskQueue.addAt(index, task)
    

    @java_hints(task="object")
    def runTask(self, task):
        with self._lock:
            return ThreadPool.__dict__["_runTask_unlocked"].__get__(self, ThreadPool)(task)

    @java_hints(task="object")
    def _runTask_unlocked(self, task):
        if not (self.isAlive):
            self.init()
        if task is not None:
            self.taskQueue.add(task)
    

    # throws InterruptedException
    def getTask(self):
        with self._lock:
            return ThreadPool.__dict__["_getTask_unlocked"].__get__(self, ThreadPool)()

    def _getTask_unlocked(self):
        if java_predicate(self.taskQueue, "isEmpty"):
            return self.NULL_RUNNABLE
        return self.taskQueue.removeAt(0)
    

    def clear(self):
        with self._lock:
            return ThreadPool.__dict__["_clear_unlocked"].__get__(self, ThreadPool)()

    def _clear_unlocked(self):
        self.taskQueue.clear()
    

    def close(self):
        with self._lock:
            return ThreadPool.__dict__["_close_unlocked"].__get__(self, ThreadPool)()

    def _close_unlocked(self):
        if self.isAlive:
            self.isAlive = False
            self.taskQueue.clear()
            self.currentPriorityRunnable = self.threadObjectUtil.NULL_PRIORITY_RUNNABLE
    

    def join(self):
        self.isAlive = False
        self.taskQueue.clear()
        self.currentPriorityRunnable = self.threadObjectUtil.NULL_PRIORITY_RUNNABLE
    

    def isBusy(self):
        if not (self.isAlive):
            return False
        if self.taskQueue.size() > 0:
            return True
        if self.runningTask:
            return True
        return False
    

    def threadStarted(self):
        pass
    

    def threadStopped(self):
        if self.numThreads == 1:
            self.isAlive = False
            self.taskQueue.clear()
            self.currentPriorityRunnable = self.threadObjectUtil.NULL_PRIORITY_RUNNABLE
    

    @java_hints(task="object")
    def startTask(self, task):
        pass
    

    @java_hints(task="object")
    def completedTask(self, task):
        pass
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
from ab.org.allbinary.thread.NullRunnable import NullRunnable
from ab.org.allbinary.thread.ThreadPoolStrings import ThreadPoolStrings
from ab.org.allbinary.thread.ThreadObjectUtil import ThreadObjectUtil


