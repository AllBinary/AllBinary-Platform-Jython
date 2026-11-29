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
# package org.allbinary.animation.vector

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.org.allbinary.animation.vector.CircleAnimation import CircleAnimation


@java_inherited_overloads
class AdjustedCircleAnimation(CircleAnimation):
    def _java_defaults(self):
        vars(self).setdefault("xAdjustment", 0)
        vars(self).setdefault("yAdjustment", 0)

    def _init_fields(self):
        if "xAdjustment" not in vars(self): self.xAdjustment = 0
        if "yAdjustment" not in vars(self): self.yAdjustment = 0
    

    @staticmethod
    def createAnimation(width, height, xAdjustment, yAdjustment, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        adjustedCircleAnimation = AdjustedCircleAnimation(width, height, basicColor)
        adjustedCircleAnimation.initXY(xAdjustment, yAdjustment)
        return adjustedCircleAnimation
    

    @staticmethod
    def createW(width, height, innerWidth, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        adjustedCircleAnimation = AdjustedCircleAnimation(width, height, basicColor)
        adjustedCircleAnimation.init(innerWidth)
        return adjustedCircleAnimation
    

    def __init__(self, width, height, basicColor):
        AdjustedCircleAnimation._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(AdjustedCircleAnimation, self).__init__(width, height, basicColor)
        AdjustedCircleAnimation._init_fields(self)
    

    def initXY(self, xAdjustment, yAdjustment):
        self.xAdjustment = xAdjustment
        self.yAdjustment = yAdjustment
    

    def init(self, innerWidth):
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        if java_predicate(AndroidUtil, "isAndroid"):
            widthPortion = (int(((int(innerWidth / 3)) * 10) / 7))
            self.xAdjustment = -(self.width >> 1) - widthPortion
            self.yAdjustment = self.xAdjustment
        else:
            self.xAdjustment = -(self.width >> 1) - innerWidth
            self.yAdjustment = self.xAdjustment
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.basicSetColorUtil.setBasicColorP3(graphics, self.getBasicColorP(), self.getColor())
        graphics.drawArc(x + self.xAdjustment, y + self.yAdjustment, self.width, self.height, 0, self.TOTAL_ANGLE)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.graphics.color.BasicColor import BasicColor


