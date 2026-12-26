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
# package org.allbinary.game.ag.layer.hud.basic

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.graphics.hud.BasicHud import BasicHud
from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface


@java_inherited_overloads
class NumberStringHud(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicHud, PaintableInterface))
    def _java_defaults(self):
        vars(self).setdefault("primitiveLongUtil", None)
        vars(self).setdefault("prependString", None)
        vars(self).setdefault("PREPEND_STRING", None)
        vars(self).setdefault("value", 0)
        vars(self).setdefault("max", 0)
        vars(self).setdefault("offset", 0)
        vars(self).setdefault("valueString", None)
        vars(self).setdefault("valueTotalDigits", 0)

    def _init_fields(self):
        if "primitiveLongUtil" not in vars(self): self.primitiveLongUtil = None
        if "prependString" not in vars(self): self.prependString = None
        if "PREPEND_STRING" not in vars(self): self.PREPEND_STRING = None
        if "value" not in vars(self): self.value = 0
        if "max" not in vars(self): self.max = 0
        if "offset" not in vars(self): self.offset = 0
        if "valueString" not in vars(self): self.valueString = None
        if "valueTotalDigits" not in vars(self): self.valueTotalDigits = 0
    

    @java_hints(prependString="str", max="int", location="int", direction="int", bufferZone="int", basicColor="BasicColor")
    def __init__(self, prependString, max, location, direction, bufferZone, basicColor):
        NumberStringHud._java_defaults(self)
        from ab.org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.math.PrimitiveLongSingleton import PrimitiveLongSingleton
        from ab.org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
        super(NumberStringHud, self).__init__(location, direction, bufferZone, basicColor)
        NumberStringHud._init_fields(self)
        self.prependString = prependString
        self.PREPEND_STRING = list(prependString)
        self.valueString = PrimitiveLongSingleton.getInstance().NUMBER_CHAR_ARRAYS[0]
        self.primitiveLongUtil = PrimitiveLongUtil.createPowerOfTen((_jw if [_jw for _jw in (max + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.max = max
        self.value = 0
        if direction == 0:
            raise RuntimeError(BasicHudFactory.getInstance().DIRECTION_EXCEPTION)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.offset = font.stringWidth(self.prependString) + MyFontProcessor.defaultCharWidth(font)
        java_super_call(super(NumberStringHud, self), "updateMeasurement", graphics)
    

    def get(self):
        return self.value
    

    @java_hints(value="int")
    def add(self, value):
        self.set((_jw if [_jw for _jw in (self.value + value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(value="int")
    def set(self, value):
        self.value = value
        if self.value > self.max:
            self.value = 0
        self.valueString = self.primitiveLongUtil.getCharArray(self.value)
        self.valueTotalDigits = self.primitiveLongUtil.getCurrentTotalDigits()
    

    @java_hints(value="int")
    def reduce(self, value):
        self.set((_jw if [_jw for _jw in (self.value - value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(NumberStringHud, self), "paintDX", graphics, self.PREPEND_STRING, 0, len(self.PREPEND_STRING), self.valueString, 0, self.valueTotalDigits, self.offset)
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        charArray = self.PREPEND_STRING
        len_ = len(self.PREPEND_STRING)
        charArray2 = self.valueString
        len2 = self.valueTotalDigits
        self.basicSetColorUtil.setBasicColorP(graphics, self.getBasicColorP())
        graphics.drawChars(charArray, 0, len_, x, y, 0)
        graphics.drawChars(charArray2, 0, len2, (_jw if [_jw for _jw in (x - self.offset,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), y, 0)
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.logic.math.PrimitiveLongSingleton import PrimitiveLongSingleton
# from org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil


