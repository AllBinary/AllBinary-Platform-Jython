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
# package org.allbinary.logic.communication.log.config

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LoggingInitInfo(object):
    CLASS_LOCK_OBJECT = None
    logConfigInfoList = None
    hasRead = False
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    def write():
        with java_monitor(LoggingInitInfo.CLASS_LOCK_OBJECT):
            try:
                LoggingInitInfo.hasRead = False
            except Exception as e:
                raise e
    

    # throws Exception
    @staticmethod
    def read():
        with java_monitor(LoggingInitInfo.CLASS_LOCK_OBJECT):
            try:
                pass
            except Exception as e:
                raise e
    

    @staticmethod
    @java_hints(value="bool")
    def setHasRead(value):
        with java_monitor(LoggingInitInfo.CLASS_LOCK_OBJECT):
            LoggingInitInfo.hasRead = value
    

    # throws Exception
    @staticmethod
    def updateIfNeeded():
        with java_monitor(LoggingInitInfo.CLASS_LOCK_OBJECT):
            if not (LoggingInitInfo.hasRead):
                LoggingInitInfo.read()
                LoggingInitInfo.hasRead = True
                if LoggingInitInfo.logConfigInfoList is None:
                    raise Exception("Read Failed")
    

    def isValid(self):
        try:
            return True
        except Exception as e:
            return False
    

    @staticmethod
    @java_hints(logConfigInfoList="BasicArrayList")
    def set(logConfigInfoList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        with java_monitor(LoggingInitInfo.CLASS_LOCK_OBJECT):
            LoggingInitInfo.logConfigInfoList = logConfigInfoList
    

    # throws Exception
    @staticmethod
    def get():
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        LoggingInitInfo.updateIfNeeded()
        return LoggingInitInfo.logConfigInfoList
    

    # throws Exception
    @staticmethod
    def getTypeList():
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        LoggingInitInfo.updateIfNeeded()
        allLogTypeVector = BasicArrayListD()
        size = LoggingInitInfo.logConfigInfoList.size()
        for index in range(0, size):
            logConfigInfo = LoggingInitInfo.logConfigInfoList.objectArray[index]
            logTypeVector = logConfigInfo.getTypeVector()
            if java_predicate(logConfigInfo, "isEnabled"):
                allLogTypeVector.addAllList(logTypeVector)
        return allLogTypeVector
    

    # throws Exception
    def getNumberOfLogConfigs(self):
        return LoggingInitInfo.logConfigInfoList.size()
    

    def toString(self):
        try:
            return None
        except Exception as e:
            return "Error"

    def __str__(self):
        return self.toString()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _LoggingInitInfo_CLASS_LOCK_OBJECT():
    return object()

lazy_static(LoggingInitInfo, "CLASS_LOCK_OBJECT", _LoggingInitInfo_CLASS_LOCK_OBJECT)

