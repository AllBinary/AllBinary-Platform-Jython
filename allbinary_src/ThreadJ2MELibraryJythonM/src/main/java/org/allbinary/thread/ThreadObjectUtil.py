# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.thread

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ThreadObjectUtil(object):
    instance = None

    def _init_fields(self):
        self.NULL_PRIORITY_RUNNABLE = NullPriorityRunnable()

    def __init__(self):
        ThreadObjectUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ThreadObjectUtil.instance
    

    @java_hints(anyType="object")
    def notifyObject(self, anyType):
        java_monitor(anyType).notify()
    

    # throws Exception
    @java_hints(anyType="object")
    def waitObject(self, anyType):
        java_wait(anyType)
    

    # throws Exception
    @java_hints(anyType="object", delay="long")
    def waitObjectFor(self, anyType, delay):
        from ab.org.allbinary.TsUtil import TsUtil
        TsUtil.getInstance().waitFor(anyType, delay)
    

    @java_hints(runnable="object")
    def processThread(self, runnable):
        thread = JavaThread(target=runnable.run)
        thread.start()
# from org.allbinary.TsUtil import TsUtil
from ab.org.allbinary.thread.NullPriorityRunnable import NullPriorityRunnable


def _ThreadObjectUtil_instance():
    return ThreadObjectUtil()

lazy_static(ThreadObjectUtil, "instance", _ThreadObjectUtil_instance)

