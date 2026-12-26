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
# package org.allbinary.input.automation.module.game

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


class GraphicsAnalysisUtil(object):
    MAX = 122
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    @java_hints(bufferedImage="BufferedImage", min_x="int", max_x="int", y="int")
    def getNominator(bufferedImage, min_x, max_x, y):
        from ab.org.allbinary.graphics.color.ColorCacheFactory import ColorCacheFactory
        from ab.org.allbinary.graphics.color.ColorCacheable import ColorCacheable
        from ab.org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
        for index in range(int(max_x), int(min_x), -1):
            colorInteger = int(bufferedImage.getRGB(index, int(y)))
            automaticCacheInterface = ColorCacheFactory.getInstance()
            colorCacheable = automaticCacheInterface.get(colorInteger)
            color = colorCacheable.getColor()
            if color.getRed() < GraphicsAnalysisUtil.MAX and color.getGreen() < GraphicsAnalysisUtil.MAX and color.getBlue() < GraphicsAnalysisUtil.MAX:
                pass
            else:
                return float((_jw if [_jw for _jw in (index - int(min_x),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        return 0.0
# from java.awt.Color import Color
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.graphics.color.ColorCacheFactory import ColorCacheFactory
# from org.allbinary.graphics.color.ColorCacheable import ColorCacheable
# from org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface


