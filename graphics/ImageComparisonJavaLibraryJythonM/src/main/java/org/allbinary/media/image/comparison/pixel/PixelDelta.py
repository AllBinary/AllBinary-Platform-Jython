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
# package org.allbinary.media.image.comparison.pixel

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.util.cache.CacheableInterface import CacheableInterface


class PixelDelta(CacheableInterface):

    def _init_fields(self):
        if "point" not in vars(self): self.point = None
        if "colorDelta" not in vars(self): self.colorDelta = None
        if "key" not in vars(self): self.key = None
    

    @java_hints(point="GPoint", colorDelta="ColorDelta")
    def __init__(self, point, colorDelta):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.media.image.comparison.color.ColorDelta import ColorDelta
        PixelDelta._init_fields(self)
        self.setPoint(point)
        self.setColorDelta(colorDelta)
        self.key = PixelDelta.getKey_j2(self.getPoint(), self.getColorDelta())
            
    

    def getKey_j0(self):
        return self.key
    

    @staticmethod
    @java_hints(point="GPoint", colorDelta="ColorDelta")
    def getKey_j2(point, colorDelta):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.image.comparison.color.ColorDelta import ColorDelta
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        return unicode(StringMaker().appendint(int(TsUtil.getInstance().hashCode(point))).append(CommonSeps.getInstance().UNDERSCORE).append(unicode(colorDelta.getKey())))

    def getKey(self, *args):
        implementation = PixelDelta.__dict__.get("getKey_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, PixelDelta)(*args)
        return super(PixelDelta, self).getKey(*args)
    

    def getPoint(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return self.point
    

    @java_hints(point="GPoint")
    def setPoint(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        self.point = point
    

    def getColorDelta(self):
        from ab.org.allbinary.media.image.comparison.color.ColorDelta import ColorDelta
        return self.colorDelta
    

    @java_hints(colorDelta="ColorDelta")
    def setColorDelta(self, colorDelta):
        from ab.org.allbinary.media.image.comparison.color.ColorDelta import ColorDelta
        self.colorDelta = colorDelta
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        return unicode(StringMaker().append("PixelDelta: Point: ").append(unicode(self.point)).append(CommonSeps.getInstance().SPACE).append(unicode(self.colorDelta)))

    def __str__(self):
        return self.toString()
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.image.comparison.color.ColorDelta import ColorDelta
# from org.allbinary.string.CommonSeps import CommonSeps


