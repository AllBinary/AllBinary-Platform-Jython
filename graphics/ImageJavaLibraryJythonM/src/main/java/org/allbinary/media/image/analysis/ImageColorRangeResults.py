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
# package org.allbinary.media.image.analysis

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class ImageColorRangeResults(object):

    def _init_fields(self):
        if "colorRangeInterface" not in vars(self): self.colorRangeInterface = None
        if "matchingPixelsChecked" not in vars(self): self.matchingPixelsChecked = 0
        if "totalPixelsChecked" not in vars(self): self.totalPixelsChecked = 0
    

    def __init__(self):
        from ab.org.allbinary.media.image.analysis.ColorRange import ColorRange
        ImageColorRangeResults._init_fields(self)
        self.setColorRangeInterface(ColorRange())
    

    def getColorRangeInterface(self):
        return self.colorRangeInterface
    

    @java_hints(colorRangeInterface="ColorRangeInterface")
    def setColorRangeInterface(self, colorRangeInterface):
        self.colorRangeInterface = colorRangeInterface
    

    def getMatchingPixelsChecked(self):
        return self.matchingPixelsChecked
    

    @java_hints(matchingPixelsChecked="long")
    def setMatchingPixelsChecked(self, matchingPixelsChecked):
        self.matchingPixelsChecked = matchingPixelsChecked
    

    def addMatchingPixelsChecked(self):
        self.matchingPixelsChecked = self.matchingPixelsChecked + 1 if self.matchingPixelsChecked != 9223372036854775807 else -9223372036854775808
    

    def getTotalPixelsChecked(self):
        return self.totalPixelsChecked
    

    def addTotalPixelsChecked(self):
        self.totalPixelsChecked = self.totalPixelsChecked + 1 if self.totalPixelsChecked != 9223372036854775807 else -9223372036854775808
    

    @java_hints(totalPixelsChecked="long")
    def setTotalPixelsChecked(self, totalPixelsChecked):
        self.totalPixelsChecked = totalPixelsChecked
    

    def getPercent(self):
        return (java_fdiv(float(self.getMatchingPixelsChecked()), float(self.getTotalPixelsChecked())))


