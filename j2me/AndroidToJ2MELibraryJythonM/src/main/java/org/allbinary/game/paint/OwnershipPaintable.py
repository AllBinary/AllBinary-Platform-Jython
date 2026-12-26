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
# package org.allbinary.game.paint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.paint.Paintable import Paintable


#AndroidToJ2ME
@java_inherited_overloads
class OwnershipPaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Paintable, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("displayInfo", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("COPYRIGHT", None)
        vars(self).setdefault("basicColor", None)
        vars(self).setdefault("color", 0)
        vars(self).setdefault("anchor", 0)
        vars(self).setdefault("COPYRIGHT_Y", 0)
        vars(self).setdefault("beginWidth", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.displayInfo = DisplayInfoSingleton.getInstance()
        self.myFontProcessor = UpdateMyFontProcessor(self)
        self.COPYRIGHT = "AllBinary Copyright (c) 2011"
        self.basicColor = BasicColorFactory.getInstance().WHITE
        self.color = int(self.basicColor)
        self.anchor = Anchor.TOP_LEFT
        if "COPYRIGHT_Y" not in vars(self): self.COPYRIGHT_Y = 0
        if "beginWidth" not in vars(self): self.beginWidth = 0
    

    @staticmethod
    def getInstance():
        return OwnershipPaintable()
    

    def __init__(self):
        OwnershipPaintable._java_defaults(self)
        super(OwnershipPaintable, self).__init__()
        OwnershipPaintable._init_fields(self)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.COPYRIGHT_Y = 2 * font.getHeight()
        self.beginWidth = (font.stringWidth(self.COPYRIGHT) >> 1)
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.basicColor = basicColor
        self.color = int(basicColor)
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.basicColor
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        graphics.setColor(self.color)
        halfWidth = self.displayInfo.getLastHalfWidth()
        height = self.displayInfo.getLastHeight()
        graphics.drawString(self.COPYRIGHT, (_jw if [_jw for _jw in (halfWidth - self.beginWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (height - self.COPYRIGHT_Y,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


