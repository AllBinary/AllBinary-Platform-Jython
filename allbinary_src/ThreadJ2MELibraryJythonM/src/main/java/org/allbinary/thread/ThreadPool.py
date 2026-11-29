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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ThreadPool(object):
    ROOT_NAME = "-PooledThread-"
    NORMAL_PRIORITY = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.NULL_RUNNABLE = NullRunnable.getInstance()
        self.threadPoolStrings = ThreadPoolStrings.getInstance()
        self.threadObjectUtil = ThreadObjectUtil.getInstance()
        if "poolName" not in vars(self): self.poolName = None
        if "priority" not in vars(self): self.priority = 0
        self.isAlive = False
        self.taskQueue = BasicArrayListUtil.getInstance().getImmutableInstance()
        if "threadID" not in vars(self): self.threadID = 0
        if "numThreads" not in vars(self): self.numThreads = 0
        if "runningTask" not in vars(self): self.runningTask = False
    

    def __init__(self, poolName, numThreads, priority):
        ThreadPool._init_fields(self)
        self.poolName = poolName
        self.priority = priority
        self.numThreads = numThreads
    

    def init(self):
        from ab.org.allbinary.thread.PooledThread import PooledThread
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        if not (self.isAlive):
            self.isAlive = True
            self.taskQueue = BasicArrayListD()
            pooledThread = None
            for i in range(0, self.numThreads):
                pooledThread = PooledThread(self)
                pooledThread.setPriority(self.priority)
                pooledThread.start()
    

    # throws Exception
    def runAPriorityTask(self):
        raise RuntimeError()
    

    def runTaskWithPriority(self, task):
        with java_monitor(self):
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
                if lowerPriorityRunnable == self.threadObjectUtil.NULL_PRIORITY_RUNNABLE:
                    self.taskQueue.add(task)
                else:
                    index = self.taskQueue.indexOf(lowerPriorityRunnable)
                    self.taskQueue.addAt(index, task)
                java_monitor(self).notify()
    

    def runTask(self, task):
        with java_monitor(self):
            if not (self.isAlive):
                self.init()
            if task is not None:
                self.taskQueue.add(task)
                java_monitor(self).notify()
    

    # throws InterruptedException
    def getTask(self):
        with java_monitor(self):
            while self.taskQueue.size() == 0:
                if not (self.isAlive):
                    return self.NULL_RUNNABLE
                java_wait(self)
            runnable = self.taskQueue.removeAt(0)
            return runnable
    

    def clear(self):
        with java_monitor(self):
            if self.isAlive:
                self.taskQueue.clear()
    

    def close(self):
        with java_monitor(self):
            if self.isAlive:
                self.isAlive = False
                self.taskQueue.clear()
    

    def join(self):
        with java_monitor(self):
            self.isAlive = False
            self.taskQueue.clear()
            java_monitor(self).notify_all()
    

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
    

    def startTask(self, task):
        pass
    

    def completedTask(self, task):
        pass
    

    def createName(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append(self.poolName).append(ThreadPool.ROOT_NAME).appendint(((setattr(self, "threadID", self.threadID + 1) or self.threadID) - 1)))
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
from ab.org.allbinary.thread.NullRunnable import NullRunnable
from ab.org.allbinary.thread.ThreadPoolStrings import ThreadPoolStrings
from ab.org.allbinary.thread.ThreadObjectUtil import ThreadObjectUtil


def _ThreadPool_NORMAL_PRIORITY():
    return 5

lazy_static(ThreadPool, "NORMAL_PRIORITY", _ThreadPool_NORMAL_PRIORITY)

