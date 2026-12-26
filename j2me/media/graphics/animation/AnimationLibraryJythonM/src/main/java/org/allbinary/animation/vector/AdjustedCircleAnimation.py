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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    @java_hints(width="int", height="int", xAdjustment="int", yAdjustment="int", basicColor="BasicColor")
    def createAnimation(width, height, xAdjustment, yAdjustment, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        adjustedCircleAnimation = AdjustedCircleAnimation(width, height, basicColor)
        adjustedCircleAnimation.initXY(xAdjustment, yAdjustment)
        return adjustedCircleAnimation
    

    @staticmethod
    @java_hints(width="int", height="int", innerWidth="int", basicColor="BasicColor")
    def createW(width, height, innerWidth, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        adjustedCircleAnimation = AdjustedCircleAnimation(width, height, basicColor)
        adjustedCircleAnimation.init(innerWidth)
        return adjustedCircleAnimation
    

    @java_hints(width="int", height="int", basicColor="BasicColor")
    def __init__(self, width, height, basicColor):
        AdjustedCircleAnimation._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(AdjustedCircleAnimation, self).__init__(width, height, basicColor)
        AdjustedCircleAnimation._init_fields(self)
    

    @java_hints(xAdjustment="int", yAdjustment="int")
    def initXY(self, xAdjustment, yAdjustment):
        self.xAdjustment = xAdjustment
        self.yAdjustment = yAdjustment
    

    @java_hints(innerWidth="int")
    def init(self, innerWidth):
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        if java_predicate(AndroidUtil, "isAndroid"):
            widthPortion = (java_idiv(((_jw if [_jw for _jw in ((java_idiv(innerWidth, 3)) * 10,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)), 7))
            self.xAdjustment = (_jw if [_jw for _jw in (-(_jw if [_jw for _jw in ((int(self.width) >> (int(1) & 31)) - widthPortion,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            self.yAdjustment = self.xAdjustment
        else:
            self.xAdjustment = (_jw if [_jw for _jw in (-(_jw if [_jw for _jw in ((int(self.width) >> (int(1) & 31)) - innerWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            self.yAdjustment = self.xAdjustment
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.basicSetColorUtil.setBasicColorP3(graphics, self.getBasicColorP(), self.getColor())
        graphics.drawArc((_jw if [_jw for _jw in (x + self.xAdjustment,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + self.yAdjustment,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.width, self.height, 0, self.TOTAL_ANGLE)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.graphics.color.BasicColor import BasicColor


