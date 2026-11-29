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

from ab.java.lang.JavaRuntimeStatic import java_divide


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
    

    def setColorRangeInterface(self, colorRangeInterface):
        self.colorRangeInterface = colorRangeInterface
    

    def getMatchingPixelsChecked(self):
        return self.matchingPixelsChecked
    

    def setMatchingPixelsChecked(self, matchingPixelsChecked):
        self.matchingPixelsChecked = matchingPixelsChecked
    

    def addMatchingPixelsChecked(self):
        self.matchingPixelsChecked += 1
    

    def getTotalPixelsChecked(self):
        return self.totalPixelsChecked
    

    def addTotalPixelsChecked(self):
        self.totalPixelsChecked += 1
    

    def setTotalPixelsChecked(self, totalPixelsChecked):
        self.totalPixelsChecked = totalPixelsChecked
    

    def getPercent(self):
        return (float(self.getMatchingPixelsChecked()) / float(self.getTotalPixelsChecked()))


