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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaBoxes import Float
from ab.java.lang.JavaBoxes import Double
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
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
    

    @java_hints(bits="long")
    def longBitsToDouble(self, bits):
        return Double.longBitsToDouble(bits)
    

    @java_hints(bits="int")
    def intBitsToFloat(self, bits):
        return Float.intBitsToFloat(bits)
    

    @java_hints(anyType="object")
    def hashCode(self, anyType):
        return hash(anyType)
    

    # throws InterruptedException
    @java_hints(any="object", timeoutMillis="long")
    def waitFor(self, any, timeoutMillis):
        anyType = any
        java_wait(anyType, timeoutMillis)
    

    # throws RecordStoreNotOpenException, InvalidRecordIDException, RecordStoreException
    @java_hints(anyType="object", recordId="int")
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
    

    @java_hints(a="str", b="str")
    def compareTo(self, a, b):
        return java_compare_to(a, b)
    

    @java_hints(a="str", b="str")
    def equalIgnoreCase(self, a, b):
        return (a.lower() == unicode(b).lower())
    

    @java_hints(anyType="object", object2="object")
    def equalsNotstring(self, anyType, object2):
        return java_equals(anyType, object2)
    

    @java_hints(anyType="object")
    def getClassClassLoader(self, anyType):
        return __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.getSystemClassLoader()
    

    @java_hints(value="str")
    def toNumberFromChar(self, value):
        return ord(value)
    

    @java_hints(value="int")
    def toNumber(self, value):
        return value
    

    @java_hints(string="str")
    def getByteArray(self, string):
        return java_get_bytes(string)
    

    @java_hints(owner="Displayable")
    def isItemListener(self, owner):
        from ab.javax.microedition.lcdui.Displayable import Displayable
        from ab.javax.microedition.lcdui.Form import Form
        if isinstance(owner, Form):
            return True
        else:
            return False
    

    def gc(self):
        __import__("ab.java.lang.System", fromlist=["System"]).System.gc()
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

