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

import time
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.thread.ThreadPool import ThreadPool


@java_inherited_overloads
class MusicThreadPool(ThreadPool):
    THREAD_POOL = None
    

    @staticmethod
    def getInstance():
        return MusicThreadPool.THREAD_POOL
    

    @java_hints(poolName="str", numThreads="int", priority="int")
    def __init__(self, poolName, numThreads, priority):
        super(MusicThreadPool, self).__init__(poolName, numThreads, priority)
    

    @java_hints(task="object")
    def runTask(self, task):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil.putF(unicode(StringMaker().append(StringUtil.getInstance().toString(task)).appendlong(int(int(time.time() * 1000)))), self, self.threadPoolStrings.ADD_TASK)
        java_super_call(super(MusicThreadPool, self), "runTask", task)
    

    @java_hints(task="object")
    def startTask(self, task):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil.putF(unicode(StringMaker().append(self.threadPoolStrings.START_TASK).append(StringUtil.getInstance().toString(task)).appendlong(int(int(time.time() * 1000)))), self, self.commonStrings.RUN)
    

    @java_hints(task="object")
    def completedTask(self, task):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil.putF(unicode(StringMaker().append(self.threadPoolStrings.COMPLETE_TASK).append(StringUtil.getInstance().toString(task)).appendlong(int(int(time.time() * 1000)))), self, self.commonStrings.RUN)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


def _MusicThreadPool_THREAD_POOL():
    from ab.org.allbinary.thread.ThreadPool import ThreadPool
    from ab.org.allbinary.thread.ThreadPool import ThreadPool
    return ThreadPool("Music", 2, ThreadPool.NORMAL_PRIORITY)

lazy_static(MusicThreadPool, "THREAD_POOL", _MusicThreadPool_THREAD_POOL)

