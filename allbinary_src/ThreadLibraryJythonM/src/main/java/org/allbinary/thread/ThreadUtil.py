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

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ThreadUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.JOIN = "join"

    def __init__(self):
        ThreadUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ThreadUtil.instance
    

    @java_hints(thread="JavaThread")
    def isRunning(self, thread):
        if thread is not None and thread.is_alive():
            return True
        else:
            return False
    

    # throws Exception
    @java_hints(thread="JavaThread")
    def join(self, thread):
        if ThreadUtil.getInstance().isRunning(thread):
            self.logUtil.putF("Waiting for Thread To Join/End", self, self.JOIN)
            thread.join()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _ThreadUtil_instance():
    return ThreadUtil()

lazy_static(ThreadUtil, "instance", _ThreadUtil_instance)

