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
# package org.allbinary.media.image.comparison.color

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.util.cache.CacheableInterface import CacheableInterface


class ColorDelta(CacheableInterface):

    def _init_fields(self):
        if "rgb1" not in vars(self): self.rgb1 = 0
        if "rgb2" not in vars(self): self.rgb2 = 0
        if "key" not in vars(self): self.key = None
    

    @java_hints(rgb1="int", rgb2="int")
    def __init__(self, rgb1, rgb2):
        ColorDelta._init_fields(self)
        self.setRgb1(rgb1)
        self.setRgb2(rgb2)
        self.key = ColorDelta.getKey_j2(rgb1, rgb2)
            
    

    def getKey_j0(self):
        return self.key
    

    @staticmethod
    @java_hints(rgb1="int", rgb2="int")
    def getKey_j2(rgb1, rgb2):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        return unicode(StringMaker().append(java_str(rgb1)).append(CommonSeps.getInstance().UNDERSCORE).append(java_str(rgb2)))

    def getKey(self, *args):
        implementation = ColorDelta.__dict__.get("getKey_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ColorDelta)(*args)
        return super(ColorDelta, self).getKey(*args)
    

    def getRgb1(self):
        return self.rgb1
    

    @java_hints(rgb1="int")
    def setRgb1(self, rgb1):
        self.rgb1 = rgb1
    

    def getRgb2(self):
        return self.rgb2
    

    @java_hints(rgb2="int")
    def setRgb2(self, rgb2):
        self.rgb2 = rgb2
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return unicode(StringMaker().append("ColorDelta: ").append(StringUtil.getInstance().toString(self.getKey())).append(" RGB1: ").appendint(self.getRgb1()).append(" RGB2: ").appendint(self.getRgb2()))

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps


