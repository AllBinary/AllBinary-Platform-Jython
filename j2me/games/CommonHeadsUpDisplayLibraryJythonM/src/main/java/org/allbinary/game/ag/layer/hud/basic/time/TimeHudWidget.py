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
# package org.allbinary.game.ag.layer.hud.basic.time

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.graphics.hud.BasicHud import BasicHud


@java_inherited_overloads
class TimeHudWidget(BasicHud):
    def _java_defaults(self):
        vars(self).setdefault("TIME_STRING", None)
        vars(self).setdefault("TIME_CHAR_ARRAY", None)
        vars(self).setdefault("offset", 0)
        vars(self).setdefault("string", None)
        vars(self).setdefault("totalDigits", 0)
        vars(self).setdefault("timer", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.math.PrimitiveLongSingleton import PrimitiveLongSingleton
        self.TIME_STRING = "Time "
        self.TIME_CHAR_ARRAY = ['T', 'i', 'm', 'e', ' ']
        if "offset" not in vars(self): self.offset = 0
        self.string = PrimitiveLongSingleton.getInstance().ZERO
        self.totalDigits = 1
        if "timer" not in vars(self): self.timer = None
    

    # throws Exception
    @staticmethod
    @java_hints(location="int", direction="int", basicColor="BasicColor", timer="HudTimer")
    def getInstance(location, direction, basicColor, timer):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return TimeHudWidget(location, direction, 2, basicColor, timer)
    

    @java_hints(location="int", direction="int", bufferZone="int", basicColor="BasicColor", timer="HudTimer")
    def __init__(self, location, direction, bufferZone, basicColor, timer):
        TimeHudWidget._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(TimeHudWidget, self).__init__(location, direction, bufferZone, basicColor)
        TimeHudWidget._init_fields(self)
        self.timer = timer
        self.set()
        self.updateMaxHeight = 14
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.updateMaxWidth = font.getSize() * 5
        self.offset = font.stringWidth(self.TIME_STRING) + MyFontProcessor.defaultStringWidth(font, 3)
        java_super_call(super(TimeHudWidget, self), "updateMeasurement", graphics)
    

    def update(self):
        self.timer.update()
        self.set()
    

    def set(self):
        self.string = self.timer.getTimeChars()
        self.totalDigits = self.timer.getCurrentTotalDigits()
    

    def getTimer(self):
        return self.timer
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(TimeHudWidget, self), "paintDX", graphics, self.TIME_CHAR_ARRAY, 0, len(self.TIME_CHAR_ARRAY), self.string, 0, self.totalDigits, self.offset)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.logic.math.PrimitiveLongSingleton import PrimitiveLongSingleton


