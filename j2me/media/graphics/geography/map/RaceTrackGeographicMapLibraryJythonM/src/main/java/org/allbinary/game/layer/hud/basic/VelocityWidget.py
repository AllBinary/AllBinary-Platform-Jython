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
# package org.allbinary.game.layer.hud.basic

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.graphics.hud.BasicHud import BasicHud


@java_inherited_overloads
class VelocityWidget(BasicHud):
    def _java_defaults(self):
        vars(self).setdefault("KILOMETERS_PER_HOUR_STR", None)
        vars(self).setdefault("totalChars", 0)
        vars(self).setdefault("velocity", 0)
        vars(self).setdefault("maxVelocity", 0)
        vars(self).setdefault("string", None)
        vars(self).setdefault("totalDigits", 0)
        vars(self).setdefault("powerOfTenVelocity", 0)
        vars(self).setdefault("primitiveLongUtil", None)
        vars(self).setdefault("offset", 0)
        vars(self).setdefault("offset2", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.math.PrimitiveLongSingleton import PrimitiveLongSingleton
        self.KILOMETERS_PER_HOUR_STR = [' ', 'k', 'm', '/', 'h']
        self.totalChars = len(self.KILOMETERS_PER_HOUR_STR)
        if "velocity" not in vars(self): self.velocity = 0
        if "maxVelocity" not in vars(self): self.maxVelocity = 0
        self.string = PrimitiveLongSingleton.getInstance().ZERO
        self.totalDigits = 1
        if "powerOfTenVelocity" not in vars(self): self.powerOfTenVelocity = 0
        if "primitiveLongUtil" not in vars(self): self.primitiveLongUtil = None
        self.offset = 0
        self.offset2 = 0
    

    @java_hints(powerOfTenVelocity="int", location="int", direction="int", basicColor="BasicColor")
    def __init__(self, powerOfTenVelocity, location, direction, basicColor):
        VelocityWidget._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
        super(VelocityWidget, self).__init__(location, direction, 2, basicColor)
        VelocityWidget._init_fields(self)
        self.powerOfTenVelocity = powerOfTenVelocity
        self.maxVelocity = powerOfTenVelocity
        self.velocity = 0
        self.primitiveLongUtil = PrimitiveLongUtil.createPowerOfTen(powerOfTenVelocity)
        self.updateMaxHeight = 14
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        font = graphics.getFont()
        self.updateMaxWidth = font.getSize() * (5 + MathUtil.getInstance().getTotalDigits(self.powerOfTenVelocity) + 1)
        java_super_call(super(VelocityWidget, self), "updateMeasurement", graphics)
        self.offset = MyFontProcessor.defaultStringWidth(font, self.primitiveLongUtil.getMaxDigits()) + MyFontProcessor.defaultStringWidth(font, 2)
        self.offset2 = self.offset - MyFontProcessor.defaultStringWidth(font, self.totalDigits) - MyFontProcessor.defaultStringWidth(font, 2)
    

    def get(self):
        return self.velocity
    

    @java_hints(value="int")
    def add(self, value):
        self.set((_jw if [_jw for _jw in (self.velocity + value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(value="int")
    def set(self, value):
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
        lastVelocity = self.velocity
        self.velocity = value
        if self.velocity > self.maxVelocity:
            self.velocity = 0
        if lastVelocity != self.velocity:
            self.string = self.primitiveLongUtil.getCharArray((_jw if [_jw for _jw in (self.velocity * 18,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            if java_predicate(OpenGLFeatureUtil.getInstance(), "isAnyThreed"):
                self.totalDigits = self.primitiveLongUtil.getCurrentTotalDigits() + 1
            else:
                self.totalDigits = self.primitiveLongUtil.getCurrentTotalDigits()
            self.myFontProcessor = self.updateMyFontProcessor
    

    @java_hints(value="int")
    def reduce(self, value):
        self.set((_jw if [_jw for _jw in (self.velocity - value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(VelocityWidget, self), "paintDXY", graphics, self.string, 0, self.totalDigits, self.KILOMETERS_PER_HOUR_STR, 0, self.totalChars, self.offset2, self.offset)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.logic.math.MathUtil import MathUtil
# from org.allbinary.logic.math.PrimitiveLongSingleton import PrimitiveLongSingleton
# from org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil


