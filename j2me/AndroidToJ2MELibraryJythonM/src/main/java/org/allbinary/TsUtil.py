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
# package org.allbinary

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_equals
import gc
import threading
from ab.java.lang.ClassLoader import ClassLoader
from ab.java.lang.JavaRuntimeStatic import lazy_static


#Android
class TsUtil(object):
    instance = None
    _lock = threading.RLock()
    

    @staticmethod
    def getInstance():
        return TsUtil.instance
    

    def longBitsToDouble(self, bits):
        return Double.longBitsToDouble(bits)
    

    def intBitsToFloat(self, bits):
        return Float.intBitsToFloat(bits)
    

    def hashCode(self, anyType):
        return hash(anyType)
    

    # throws InterruptedException
    def waitFor(self, any, timeoutMillis):
        anyType = any
        java_wait(anyType, timeoutMillis)
    

    # throws RecordStoreNotOpenException, InvalidRecordIDException, RecordStoreException
    def getRecord(self, anyType, recordId):
        from ab.javax.microedition.rms.InvalidRecordIDException import InvalidRecordIDException
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.javax.microedition.rms.RecordStoreException import RecordStoreException
        from ab.javax.microedition.rms.RecordStoreNotOpenException import RecordStoreNotOpenException
        from ab.org.allbinary.logic.NullUtil import NullUtil
        recordStore = anyType
        data = None
        with java_monitor(self):
            data = [0] * (recordStore.getRecordSize(recordId))
            recordStore.getRecord(recordId, data, 0)
        return (NullUtil.getInstance().NULL_BYTE_ARRAY if len(data) < 1 else data)
    

    def compareTo(self, a, b):
        return ((a > b) - (a < b))
    

    def equalIgnoreCase(self, a, b):
        return (a.lower() == unicode(b).lower())
    

    def equalsNotstring(self, anyType, object2):
        return java_equals(anyType, object2)
    

    def getClassClassLoader(self, anyType):
        return __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.getSystemClassLoader()
    

    def toNumberFromChar(self, value):
        return ord(value)
    

    def toNumber(self, value):
        return value
    

    def getByteArray(self, string):
        return list(string.encode())
    

    def isItemListener(self, owner):
        from ab.javax.microedition.lcdui.Displayable import Displayable
        from ab.javax.microedition.lcdui.Form import Form
        if isinstance(owner, Form):
            return True
        else:
            return False
    

    def gc(self):
        gc.collect()
# from javax.microedition.lcdui.Displayable import Displayable
# from javax.microedition.lcdui.Form import Form
# from javax.microedition.rms.InvalidRecordIDException import InvalidRecordIDException
# from javax.microedition.rms.RecordStore import RecordStore
# from javax.microedition.rms.RecordStoreException import RecordStoreException
# from javax.microedition.rms.RecordStoreNotOpenException import RecordStoreNotOpenException
# from org.allbinary.logic.NullUtil import NullUtil


def _TsUtil_instance():
    return TsUtil()

lazy_static(TsUtil, "instance", _TsUtil_instance)

