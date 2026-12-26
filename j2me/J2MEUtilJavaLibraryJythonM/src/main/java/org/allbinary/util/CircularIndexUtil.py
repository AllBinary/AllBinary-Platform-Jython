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
# package org.allbinary.util

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CircularIndexUtil(object):
    NULL_CIRCULAR_INDEX_UTIL = None

    def _init_fields(self):
        self.index = 0
        self.lastIndex = 0
        self.size = 0
    

    @java_hints(index="int", size="int")
    def __init__(self, index, size):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        CircularIndexUtil._init_fields(self)
        self.setSize(size)
        self.setIndex(index)
    

    def next(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if self.index >= self.lastIndex:
            self.index = 0
        else:
            self.index = self.index + 1 if self.index != 2147483647 else -2147483648
        return self.index
    

    def previous(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if self.index < 1:
            self.index = self.lastIndex
        else:
            self.index = self.index - 1 if self.index != -2147483648 else 2147483647
        return self.index
    

    @java_hints(index="int")
    def setIndex(self, index):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if index > self.lastIndex:
            return
        self.index = index
    

    def getIndex(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.index
    

    @staticmethod
    @java_hints(max="int")
    def createInstance(max):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return CircularIndexUtil(0, max)
    

    @staticmethod
    @java_hints(index="int", max="int")
    def createInstanceAt(index, max):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return CircularIndexUtil(index, max)
    

    @java_hints(size="int")
    def setSize(self, size):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.size = size
        self.lastIndex = (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.index = 0
    

    def getSize(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.size
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return unicode(StringMaker().append(CommonLabels.getInstance().INDEX_LABEL).appendint(self.index).append("lastIndex: ").appendint(self.lastIndex).append("size: ").appendint(self.size))

    def __str__(self):
        return self.toString()
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
# from jsinterop.annotations.JsProperty import JsProperty


def _CircularIndexUtil_NULL_CIRCULAR_INDEX_UTIL():
    return CircularIndexUtil(0, 0)

lazy_static(CircularIndexUtil, "NULL_CIRCULAR_INDEX_UTIL", _CircularIndexUtil_NULL_CIRCULAR_INDEX_UTIL)

