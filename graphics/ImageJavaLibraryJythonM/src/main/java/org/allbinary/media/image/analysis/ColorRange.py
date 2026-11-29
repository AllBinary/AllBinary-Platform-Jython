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

from ab.org.allbinary.media.image.analysis.ColorRangeInterface import ColorRangeInterface


class ColorRange(ColorRangeInterface):

    def _init_fields(self):
        if "minRed" not in vars(self): self.minRed = 0
        if "maxRed" not in vars(self): self.maxRed = 0
        if "minGreen" not in vars(self): self.minGreen = 0
        if "maxGreen" not in vars(self): self.maxGreen = 0
        if "minBlue" not in vars(self): self.minBlue = 0
        if "maxBlue" not in vars(self): self.maxBlue = 0
    

    def __init__(self):
        ColorRange._init_fields(self)
        self.minRed = 0
        self.maxRed = 0
        self.minGreen = 0
        self.maxGreen = 0
        self.minBlue = 0
        self.maxBlue = 0
    

    def getMinRed(self):
        return self.minRed
    

    def setMinRed(self, minRed):
        self.minRed = minRed
    

    def getMaxRed(self):
        return self.maxRed
    

    def setMaxRed(self, maxRed):
        self.maxRed = maxRed
    

    def getMinGreen(self):
        return self.minGreen
    

    def setMinGreen(self, minGreen):
        self.minGreen = minGreen
    

    def getMaxGreen(self):
        return self.maxGreen
    

    def setMaxGreen(self, maxGreen):
        self.maxGreen = maxGreen
    

    def getMinBlue(self):
        return self.minBlue
    

    def setMinBlue(self, minBlue):
        self.minBlue = minBlue
    

    def getMaxBlue(self):
        return self.maxBlue
    

    def setMaxBlue(self, maxBlue):
        self.maxBlue = maxBlue
    

    def isInRange(self, color):
        if color.getRed() >= self.getMinRed() and color.getRed() <= self.getMaxRed() and color.getGreen() >= self.getMinGreen() and color.getGreen() <= self.getMaxGreen() and color.getBlue() >= self.getMinBlue() and color.getBlue() <= self.getMaxBlue():
            return True
        else:
            return False
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append("getMinRed(): ")
        stringBuffer.appendint(self.getMinRed())
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        stringBuffer.append("getMaxRed(): ")
        stringBuffer.appendint(self.getMaxRed())
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        stringBuffer.append("getMinGreen(): ")
        stringBuffer.appendint(self.getMinGreen())
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        stringBuffer.append("getMaxGreen(): ")
        stringBuffer.appendint(self.getMaxGreen())
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        stringBuffer.append("getMinBlue(): ")
        stringBuffer.appendint(self.getMinGreen())
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        stringBuffer.append("getMaxBlue(): ")
        stringBuffer.appendint(self.getMaxBlue())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from java.awt.Color import Color
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


