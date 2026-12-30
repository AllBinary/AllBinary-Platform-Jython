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
# package org.allbinary.game.ag.layer.hud.basic.level

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import math
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_fmax, java_fmin
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.graphics.hud.BasicHud import BasicHud
from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface


@java_inherited_overloads
class LevelHudWidget(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicHud, PaintableInterface))
    def _java_defaults(self):
        vars(self).setdefault("level", 0)
        vars(self).setdefault("maxlevel", 0)
        vars(self).setdefault("levelString", None)
        vars(self).setdefault("levelNumberCharArray", None)
        vars(self).setdefault("levelNumberTotalDigits", 0)
        vars(self).setdefault("offset", 0)
        vars(self).setdefault("primitiveLongUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if "level" not in vars(self): self.level = 0
        if "maxlevel" not in vars(self): self.maxlevel = 0
        if "levelString" not in vars(self): self.levelString = None
        self.levelNumberCharArray = NullUtil.getInstance().NULL_CHAR_ARRAY
        if "levelNumberTotalDigits" not in vars(self): self.levelNumberTotalDigits = 0
        if "offset" not in vars(self): self.offset = 0
        if "primitiveLongUtil" not in vars(self): self.primitiveLongUtil = None
    

    # throws Exception
    @staticmethod
    @java_hints(maxlevel="int", location="int", direction="int")
    def createHud(maxlevel, location, direction):
        return LevelHudWidget(maxlevel, location, direction)
    

    @java_hints(maxlevel="int", location="int", direction="int")
    def __init__(self, maxlevel, location, direction):
        LevelHudWidget._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
        super(LevelHudWidget, self).__init__(location, direction, 2, BasicColorFactory.getInstance().GREY)
        LevelHudWidget._init_fields(self)
        self.primitiveLongUtil = PrimitiveLongUtil.createPowerOfTen(1000)
        LEVEL = "Lv "
        self.levelString = list(LEVEL)
        self.maxlevel = maxlevel
        self.level = maxlevel
        self.update()
        self.updateMaxHeight = 14
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.offset = font.charsWidth(self.levelString, 0, len(self.levelString)) + font.getSize()
        self.updateMaxWidth = max(font.getSize() * 4, self.offset + MyFontProcessor.defaultStringWidth(font, 2))
        java_super_call(super(LevelHudWidget, self), "updateMeasurement", graphics)
    

    def update(self):
        self.levelNumberCharArray = self.primitiveLongUtil.getCharArray(self.level)
        self.levelNumberTotalDigits = self.primitiveLongUtil.getCurrentTotalDigits()
    

    @java_hints(level="int")
    def setLevel(self, level):
        self.level = level
        self.update()
    

    def nextLevel(self):
        self.level = self.level + 1 if self.level != 2147483647 else -2147483648
        self.update()
    

    def previousLevel(self):
        self.level = self.level - 1 if self.level != -2147483648 else 2147483647
        if self.level < 0:
            self.level = 0
        self.update()
    

    def isComplete(self):
        if self.level <= self.maxlevel:
            return False
        else:
            return True
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(LevelHudWidget, self), "paintDX", graphics, self.levelString, 0, len(self.levelString), self.levelNumberCharArray, 0, self.levelNumberTotalDigits, self.offset)
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil


