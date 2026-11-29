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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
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
    def createHud(maxlevel, location, direction):
        return LevelHudWidget(maxlevel, location, direction)
    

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
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        font = graphics.getFont()
        self.updateMaxWidth = font.getSize() * 4
        self.offset = font.charsWidth(self.levelString, 0, len(self.levelString)) + font.getSize()
        java_super_call(super(LevelHudWidget, self), "updateMeasurement", graphics)
    

    def update(self):
        self.levelNumberCharArray = self.primitiveLongUtil.getCharArray(self.level)
        self.levelNumberTotalDigits = self.primitiveLongUtil.getCurrentTotalDigits()
    

    def setLevel(self, level):
        self.level = level
        self.update()
    

    def nextLevel(self):
        self.level += 1
        self.update()
    

    def previousLevel(self):
        self.level -= 1
        if self.level < 0:
            self.level = 0
        self.update()
    

    def isComplete(self):
        if self.level <= self.maxlevel:
            return False
        else:
            return True
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(LevelHudWidget, self), "paintDX", graphics, self.levelString, 0, len(self.levelString), self.levelNumberCharArray, 0, self.levelNumberTotalDigits, self.offset)
    

    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil


