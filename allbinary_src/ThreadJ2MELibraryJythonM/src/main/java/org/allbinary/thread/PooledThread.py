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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading


@java_inherited_overloads
class PooledThread(JavaThread):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("threadObjectUtil", None)
        vars(self).setdefault("threadPool", None)
        vars(self).setdefault("INTERRUPT_EXCEPTION", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.threadObjectUtil = ThreadObjectUtil.getInstance()
        if "threadPool" not in vars(self): self.threadPool = None
        self.INTERRUPT_EXCEPTION = "Exit InterruptedException"
    

    @java_hints(threadPool="ThreadPool")
    def __init__(self, threadPool):
        PooledThread._java_defaults(self)
        super(PooledThread, self).__init__(name=threadPool.createName())
        PooledThread._init_fields(self)
        self.logUtil.putF(self.commonStrings.CONSTRUCTOR, self, self.commonStrings.CONSTRUCTOR)
        self.threadPool = threadPool
    

    def run(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.threadPool.threadStarted()
        while True:
            task2 = self.threadObjectUtil.NULL_PRIORITY_RUNNABLE
            try:
                task2 = self.threadPool.getTask()
                if task2 is self.threadPool.NULL_RUNNABLE:
                    return
                self.threadPool.runningTask = True
                self.threadPool.startTask(task2)
            except InterruptedError as ex:
                logUtil = LogUtil.getInstance()
                logUtil.putF(self.INTERRUPT_EXCEPTION, self, self.commonStrings.RUN)
                break
            if task2 is self.threadObjectUtil.NULL_PRIORITY_RUNNABLE:
                break
            try:
                task2.run()
                self.threadPool.completedTask(task2)
                self.threadPool.runningTask = False
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                logUtil = LogUtil.getInstance()
                logUtil.put(unicode(StringMaker().append(self.commonStrings.EXCEPTION_LABEL).append(StringUtil.getInstance().toString(task2))), self, self.commonStrings.RUN, e)
        self.threadPool.threadStopped()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.thread.ThreadObjectUtil import ThreadObjectUtil


