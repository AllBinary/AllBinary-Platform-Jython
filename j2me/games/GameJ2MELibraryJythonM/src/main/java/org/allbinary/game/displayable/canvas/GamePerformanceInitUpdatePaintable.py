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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.paint.InitUpdatePaintable import InitUpdatePaintable


@java_inherited_overloads
class GamePerformanceInitUpdatePaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(InitUpdatePaintable, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("halfHeight", 0)
        vars(self).setdefault("yArray", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("baseRefreshHelperCharArray", None)
        vars(self).setdefault("defaultStringWidth", 0)
        vars(self).setdefault("RED", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        self.halfHeight = DisplayInfoSingleton.getInstance().getLastHalfHeight()
        self.yArray = [((((self.halfHeight + 30) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), ((((self.halfHeight + 30) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), ((((self.halfHeight + 30 + 15) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), ((((self.halfHeight + 30 + 15) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), ((((self.halfHeight + 30 + 30) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), ((((self.halfHeight + 30 + 30) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), ((((self.halfHeight + 30 + 45) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), ((((self.halfHeight + 30 + 45) + 0x80000000) & 0xFFFFFFFF) - 0x80000000)]
        self.myFontProcessor = UpdateMyFontProcessor(self)
        self.baseRefreshHelperCharArray = [['\0'] * (0) for _ in range(0)]
        if "defaultStringWidth" not in vars(self): self.defaultStringWidth = 0
        self.RED = int(BasicColorFactory.getInstance().RED)

    def __init__(self):
        GamePerformanceInitUpdatePaintable._java_defaults(self)
        super(GamePerformanceInitUpdatePaintable, self).__init__()
        GamePerformanceInitUpdatePaintable._init_fields(self)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.defaultStringWidth = MyFontProcessor.defaultStringWidth(font, 2)
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def init(self):
        pass
    

    def update(self):
        from ab.org.allbinary.canvas.GameStatisticsFactory import GameStatisticsFactory
        self.baseRefreshHelperCharArray = GameStatisticsFactory.getInstance().to2DCharArray()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        graphics.setColor(self.RED)
        charArray = None
        charArray2 = None
        size2 = 0
        size3 = 0
        size = (_jw if [_jw for _jw in (len(self.baseRefreshHelperCharArray) - 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        for index in range(size, 0 - 1, -2):
            charArray = self.baseRefreshHelperCharArray[index]
            charArray2 = self.baseRefreshHelperCharArray[index + 1]
            size2 = len(charArray)
            size3 = len(charArray2)
            graphics.drawChars(charArray, 0, size2, 0, self.yArray[index], 0)
            graphics.drawChars(charArray2, 0, size3, (_jw if [_jw for _jw in (size2 * self.defaultStringWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.yArray[index + 1], 0)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.canvas.GameStatisticsFactory import GameStatisticsFactory
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor


