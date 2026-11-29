# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.form.item.ABCustomImageItem import ABCustomImageItem
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface


@java_inherited_overloads
class TechnologyRTSInterfaceImageItem(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ABCustomImageItem, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("rtsInterface", None)
        vars(self).setdefault("primitiveLongUtil", None)
        vars(self).setdefault("LEVEL", None)
        vars(self).setdefault("COST", None)
        vars(self).setdefault("DOLLAR", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("costString", None)
        vars(self).setdefault("costLength", 0)
        vars(self).setdefault("levelString", None)
        vars(self).setdefault("levelLength", 0)
        vars(self).setdefault("adjustedCostLabelY", 0)
        vars(self).setdefault("adjustedCostX", 0)
        vars(self).setdefault("adjustedCostY", 0)
        vars(self).setdefault("adjustedLevelX", 0)
        vars(self).setdefault("adjustedLevelY", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.java.character.CharArrayFactory import CharArrayFactory
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
        if "rtsInterface" not in vars(self): self.rtsInterface = None
        self.primitiveLongUtil = PrimitiveLongUtil.createPowerOfTen(10000)
        self.LEVEL = "Level"
        self.COST = "Cost"
        self.DOLLAR = "$"
        self.myFontProcessor = UpdateMyFontProcessor(self)
        self.costString = CharArrayFactory.getInstance().getZeroCharArray()
        if "costLength" not in vars(self): self.costLength = 0
        self.levelString = CharArrayFactory.getInstance().getZeroCharArray()
        if "levelLength" not in vars(self): self.levelLength = 0
        if "adjustedCostLabelY" not in vars(self): self.adjustedCostLabelY = 0
        if "adjustedCostX" not in vars(self): self.adjustedCostX = 0
        if "adjustedCostY" not in vars(self): self.adjustedCostY = 0
        if "adjustedLevelX" not in vars(self): self.adjustedLevelX = 0
        if "adjustedLevelY" not in vars(self): self.adjustedLevelY = 0
    

    def __init__(self, label, img, layout, altText, basicColor, rtsInterface):
        TechnologyRTSInterfaceImageItem._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(TechnologyRTSInterfaceImageItem, self).__init__(label, img, layout, altText, basicColor, 0)
        TechnologyRTSInterfaceImageItem._init_fields(self)
        self.rtsInterface = rtsInterface
        self.update()
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        fontHeight = font.getHeight()
        imageHeight = 0
        image = self.getImage()
        if image != NullImage.NULL_IMAGE:
            imageHeight = image.getHeight()
        self.adjustedCostLabelY = -self.yOffset + imageHeight - (3 * fontHeight)
        self.adjustedCostY = -self.yOffset + imageHeight - (2 * fontHeight)
        self.adjustedCostX = 2 + (len(self.DOLLAR) * (fontHeight - 1))
        self.adjustedLevelY = -self.yOffset + imageHeight - fontHeight
        self.adjustedLevelX = 2 + (len(self.LEVEL) * (fontHeight - 1))
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def getRtsInterface(self):
        return self.rtsInterface
    

    def update(self):
        self.costString = self.primitiveLongUtil.getCharArray(self.getRtsInterface().getUpgradeCost())
        self.levelString = self.primitiveLongUtil.getCharArray(self.getRtsInterface().getLevel())
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        java_super_call(super(TechnologyRTSInterfaceImageItem, self), "paintXY", graphics, x, y)
        xa = x + 2
        graphics.drawString(self.COST, xa, y + self.adjustedCostLabelY, 0)
        graphics.drawString(self.DOLLAR, xa, y + self.adjustedCostY, 0)
        graphics.drawChars(self.costString, 0, self.costLength, x + self.adjustedCostX, y + self.adjustedCostY, 0)
        graphics.drawString(self.LEVEL, xa, y + self.adjustedLevelY, 0)
        graphics.drawChars(self.levelString, 0, self.levelLength, x + self.adjustedLevelX, y + self.adjustedLevelY, 0)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.logic.java.character.CharArrayFactory import CharArrayFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil


