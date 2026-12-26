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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.util.cache.BaseBasicArrayListCache import BaseBasicArrayListCache
from ab.org.allbinary.logic.util.cache.CacheInterface import CacheInterface


@java_inherited_overloads
class IndexedBasicArrayListCache(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BaseBasicArrayListCache, CacheInterface))
    def _java_defaults(self):
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("size", 0)
        vars(self).setdefault("index", 0)

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        self.size = 0
        self.index = 0
    

    # throws Exception
    @staticmethod
    @java_hints(size="int")
    def createCache(size):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        indexedBasicArrayListCache = IndexedBasicArrayListCache()
        indexedBasicArrayListCache.init(size)
        return indexedBasicArrayListCache
    

    def __init__(self):
        IndexedBasicArrayListCache._java_defaults(self)
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        super(IndexedBasicArrayListCache, self).__init__()
        IndexedBasicArrayListCache._init_fields(self)
    

    # throws Exception
    @java_hints(size="int")
    def init(self, size):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if self.size < size:
            self.list_.ensureCapacity(size)
            for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.size - 1, -1):
                self.addDefault()
            self.size = size
    

    @java_hints(index="int")
    def getAt(self, index):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.list_.objectArray[index]
    

    # throws Exception
    def addDefault(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        pass
    

    # throws Exception
    @java_hints(anyType="object")
    def addObject(self, anyType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.list_.add(anyType)
    

    # throws Exception
    @java_hints(cacheableInterface="CacheableInterface")
    def add(self, cacheableInterface):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.list_.add(cacheableInterface)
    

    # throws Exception
    @java_hints(cacheableInterfaces="list[CacheableInterface]")
    def addArray(self, cacheableInterfaces):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        raise Exception("No Imple")
    

    def clear(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.index = 0
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.string.CommonStrings import CommonStrings
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
# from jsinterop.annotations.JsProperty import JsProperty


