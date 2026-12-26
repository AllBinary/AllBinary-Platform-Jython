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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class ImageColorResults(object):

    def _init_fields(self):
        if "colorRange" not in vars(self): self.colorRange = None
        if "colorAverage" not in vars(self): self.colorAverage = None
    

    def __init__(self):
        from ab.org.allbinary.media.image.analysis.ColorRange import ColorRange
        from ab.org.allbinary.media.image.analysis.ColorAverage import ColorAverage
        ImageColorResults._init_fields(self)
        self.setColorRange(ColorRange())
        self.getColorRange().setMaxRed(-1)
        self.getColorRange().setMaxGreen(-1)
        self.getColorRange().setMaxBlue(-1)
        self.getColorRange().setMinRed(256)
        self.getColorRange().setMinGreen(256)
        self.getColorRange().setMinBlue(256)
        self.setColorAverage(ColorAverage())
    

    def getColorRange(self):
        return self.colorRange
    

    @java_hints(colorRange="ColorRange")
    def setColorRange(self, colorRange):
        self.colorRange = colorRange
    

    def getColorAverage(self):
        return self.colorAverage
    

    @java_hints(colorAverage="ColorAverage")
    def setColorAverage(self, colorAverage):
        self.colorAverage = colorAverage


