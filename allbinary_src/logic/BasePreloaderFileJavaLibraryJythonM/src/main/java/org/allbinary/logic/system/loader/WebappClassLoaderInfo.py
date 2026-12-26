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
# package org.allbinary.logic.system.loader

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.ClassLoader import ClassLoader
from ab.java.lang.JavaRuntimeStatic import lazy_static


class WebappClassLoaderInfo(object):
    CLASS_LOCK_OBJECT = None
    classLoader = None
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(classLoader="ClassLoader")
    def setLoader(classLoader):
        with java_monitor(WebappClassLoaderInfo.CLASS_LOCK_OBJECT):
            WebappClassLoaderInfo.classLoader = classLoader
    

    @staticmethod
    def getLoader():
        with java_monitor(WebappClassLoaderInfo.CLASS_LOCK_OBJECT):
            return WebappClassLoaderInfo.classLoader
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.thread.SynchObject import SynchObject


def _WebappClassLoaderInfo_CLASS_LOCK_OBJECT():
    from ab.org.allbinary.thread.SynchObject import SynchObject
    return SynchObject()

lazy_static(WebappClassLoaderInfo, "CLASS_LOCK_OBJECT", _WebappClassLoaderInfo_CLASS_LOCK_OBJECT)

def _WebappClassLoaderInfo_classLoader():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(WebappClassLoaderInfo, "classLoader", _WebappClassLoaderInfo_classLoader)

