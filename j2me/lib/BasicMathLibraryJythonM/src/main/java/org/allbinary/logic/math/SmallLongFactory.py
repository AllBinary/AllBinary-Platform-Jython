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
# package org.allbinary.logic.math

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SmallLongFactory(object):
    instance = None

    def _init_fields(self):
        self.NEGATIVE_MAX = 500
        self.POSITIVE_MAX = 0x2D1
        self.INTEGER_ARRAY = [None] * (((((self.NEGATIVE_MAX + self.POSITIVE_MAX) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.STRING_ARRAY = [None] * (((((self.NEGATIVE_MAX + self.POSITIVE_MAX) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.MIN = 0
        self.lastMin = 0
        self.lastNegativeMin = 0
    

    @staticmethod
    def getInstance():
        return SmallLongFactory.instance
    

    @java_hints(value="int", negativeValue="int")
    def initWithRange(self, value, negativeValue):
        for index in range((_jw if [_jw for _jw in (value - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.lastMin - 1, -1):
            self.INTEGER_ARRAY.__setitem__(index + self.NEGATIVE_MAX, int(index))
        for index in range((_jw if [_jw for _jw in (negativeValue - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.lastNegativeMin - 1, -1):
            self.INTEGER_ARRAY.__setitem__(index, int((_jw if [_jw for _jw in (-index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        if self.lastMin < value:
            self.lastMin = value
            self.MIN = value
        if self.lastNegativeMin < negativeValue:
            self.lastNegativeMin = negativeValue
    

    def init(self):
        if self.INTEGER_ARRAY[0] is None:
            if self.lastMin < self.POSITIVE_MAX or self.lastNegativeMin < self.NEGATIVE_MAX:
                for index in range((_jw if [_jw for _jw in (self.POSITIVE_MAX - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.lastMin - 1, -1):
                    self.INTEGER_ARRAY.__setitem__(index + self.NEGATIVE_MAX, int(index))
                for index in range((_jw if [_jw for _jw in (self.NEGATIVE_MAX - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.lastNegativeMin - 1, -1):
                    self.INTEGER_ARRAY.__setitem__(index, int((_jw if [_jw for _jw in (-index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
                self.lastMin = self.POSITIVE_MAX
                self.lastNegativeMin = self.NEGATIVE_MAX
    

    def __init__(self):
        SmallLongFactory._init_fields(self)
    

    @java_hints(index="long")
    def getInstanceNoThrow(self, index):
        if (_jw if [_jw for _jw in (index + self.NEGATIVE_MAX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000) > (_jw if [_jw for _jw in (len(self.INTEGER_ARRAY) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return self.INTEGER_ARRAY[-1 + self.NEGATIVE_MAX]
        return self.INTEGER_ARRAY[((_jw if [_jw for _jw in (index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)) + self.NEGATIVE_MAX]
    

    @java_hints(index="int")
    def getString(self, index):
        i = (_jw if [_jw for _jw in (index + self.NEGATIVE_MAX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if self.STRING_ARRAY[i] is None:
            self.STRING_ARRAY.__setitem__(i, unicode(self.INTEGER_ARRAY[i]))
        return self.STRING_ARRAY[i]


def _SmallLongFactory_instance():
    return SmallLongFactory()

lazy_static(SmallLongFactory, "instance", _SmallLongFactory_instance)

