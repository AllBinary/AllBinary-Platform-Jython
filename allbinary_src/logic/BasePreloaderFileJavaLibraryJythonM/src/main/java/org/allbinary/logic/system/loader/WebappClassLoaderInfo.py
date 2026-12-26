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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.ClassLoader import ClassLoader
from ab.java.lang.JavaRuntimeStatic import lazy_static


class WebappClassLoaderInfo(object):
    classLoader = None
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(classLoader="ClassLoader")
    def setLoader(classLoader):
        with WebappClassLoaderInfo._lock:
            return WebappClassLoaderInfo._setLoader_unlocked(classLoader)

    @staticmethod
    @java_hints(classLoader="ClassLoader")
    def _setLoader_unlocked(classLoader):
        WebappClassLoaderInfo.classLoader = classLoader
    

    @staticmethod
    def getLoader():
        with WebappClassLoaderInfo._lock:
            return WebappClassLoaderInfo._getLoader_unlocked()

    @staticmethod
    def _getLoader_unlocked():
        return WebappClassLoaderInfo.classLoader
# from org.allbinary.logic.NullUtil import NullUtil


def _WebappClassLoaderInfo_classLoader():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(WebappClassLoaderInfo, "classLoader", _WebappClassLoaderInfo_classLoader)

