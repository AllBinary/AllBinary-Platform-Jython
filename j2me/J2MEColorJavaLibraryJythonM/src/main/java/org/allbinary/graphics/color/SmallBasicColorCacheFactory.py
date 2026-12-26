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
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SmallBasicColorCacheFactory(object):
    instance = None

    def _init_fields(self):
        self.SIZE = 255
        self.INDEX_TO_COLOR = [0] * (self.SIZE)
        self.BASIC_COLOR_ARRAY = [None] * (self.SIZE)
        self.colorIndex = 0
    

    @staticmethod
    def getInstance():
        return SmallBasicColorCacheFactory.instance
    

    def __init__(self):
        SmallBasicColorCacheFactory._init_fields(self)
    

    @java_hints(basicDefaultColor="BasicColor")
    def add(self, basicDefaultColor):
        self.BASIC_COLOR_ARRAY[self.colorIndex] = basicDefaultColor
        self.INDEX_TO_COLOR.__setitem__(self.colorIndex, int(basicDefaultColor))
        self.colorIndex = self.colorIndex + 1 if self.colorIndex != 2147483647 else -2147483648
    

    @java_hints(colorAsInt="int")
    def getAndOrCreate(self, colorAsInt):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        basicColor = None
        for index in range(0, self.SIZE):
            if self.INDEX_TO_COLOR[index] == colorAsInt:
                return self.BASIC_COLOR_ARRAY[index]
        ALPHA_MASK = (0xFF000000 - 0x100000000)
        basicColor = BasicColorFactory.getInstance().createInstanceAN(colorAsInt & ALPHA_MASK, colorAsInt & 0x00FFFFFF, StringUtil.getInstance().EMPTY_STRING)
        self.add(basicColor)
        return basicColor
# from org.allbinary.logic.string.StringUtil import StringUtil


def _SmallBasicColorCacheFactory_instance():
    return SmallBasicColorCacheFactory()

lazy_static(SmallBasicColorCacheFactory, "instance", _SmallBasicColorCacheFactory_instance)

