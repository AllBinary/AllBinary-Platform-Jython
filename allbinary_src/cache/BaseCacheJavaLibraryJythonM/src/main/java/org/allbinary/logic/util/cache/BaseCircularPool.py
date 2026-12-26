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
# package org.allbinary.logic.util.cache

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading


class BaseCircularPool(object):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        self.circularIndexUtil = CircularIndexUtil.NULL_CIRCULAR_INDEX_UTIL
        self.OBJECT_ARRAY = NullUtil.getInstance().NULL_OBJECT_ARRAY

    def __init__(self):
        BaseCircularPool._init_fields(self)
    

    # throws Exception
    def getNextInstance(self):
        with self._lock:
            return BaseCircularPool.__dict__["_getNextInstance_unlocked"].__get__(self, BaseCircularPool)()

    def _getNextInstance_unlocked(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        anyType = self.OBJECT_ARRAY[self.circularIndexUtil.getIndex()]
        self.circularIndexUtil.next()
        return anyType
    

    @java_hints(allBinaryObjectFactoryInterface="AllBinaryObjectFactoryInterface")
    def init(self, allBinaryObjectFactoryInterface):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.circularIndexUtil.setIndex(0)
        size = self.circularIndexUtil.getSize()
        for index in range(0, size):
            self.OBJECT_ARRAY.__setitem__(index, allBinaryObjectFactoryInterface.getInstance())
    

    # throws Exception
    @java_hints(index="int")
    def getInstance(self, index):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.OBJECT_ARRAY[index]
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsProperty import JsProperty


