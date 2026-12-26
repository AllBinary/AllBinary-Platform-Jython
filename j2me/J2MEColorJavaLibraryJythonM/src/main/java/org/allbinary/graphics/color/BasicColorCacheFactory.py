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
# package org.allbinary.graphics.color

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicColorCacheFactory(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        self.hashtable = StdUtil.getInstance().createHashtable()
    

    @staticmethod
    def getInstance():
        return BasicColorCacheFactory.instance
    

    def __init__(self):
        BasicColorCacheFactory._init_fields(self)
    

    @java_hints(basicDefaultColor="BasicColor")
    def add(self, basicDefaultColor):
        self.hashtable.put(int(int(basicDefaultColor)), basicDefaultColor)
    

    @java_hints(integer="int")
    def getAndOrCreate(self, integer):
        with self._lock:
            return BasicColorCacheFactory.__dict__["_getAndOrCreate_unlocked"].__get__(self, BasicColorCacheFactory)(integer)

    @java_hints(integer="int")
    def _getAndOrCreate_unlocked(self, integer):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        basicColor = self.hashtable.get(integer)
        if basicColor is None:
            basicColor = BasicColorFactory.getInstance().createInstance(int(integer))
            self.hashtable.put(integer, basicColor)
        return basicColor
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable


def _BasicColorCacheFactory_instance():
    return BasicColorCacheFactory()

lazy_static(BasicColorCacheFactory, "instance", _BasicColorCacheFactory_instance)

