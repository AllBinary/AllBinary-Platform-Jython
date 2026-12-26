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
# package org.allbinary.graphics.draw

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface


class CanvasDrawLineString(UpdateMyFontInterface):
    NULL_CANVAS_DRAW_LINE_STRING = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        self.drawStringUtil = DrawStringUtil.getInstance()
        self.myFontProcessor = UpdateMyFontProcessor(self)
        if "x" not in vars(self): self.x = 0
        if "y" not in vars(self): self.y = 0
        self.fontHeight = 0
    

    @java_hints(x="int", y="int")
    def __init__(self, x, y):
        CanvasDrawLineString._init_fields(self)
        self.x = x
        self.y = y
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.fontHeight = font.getHeight()
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    @java_hints(graphics="Graphics", string="str", line="int")
    def paint(self, graphics, string, line):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        self.drawStringUtil.drawCenterString(graphics, string, 0, len(string), self.x, (_jw if [_jw for _jw in (self.y + (line * self.fontHeight),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
from ab.org.allbinary.graphics.draw.DrawStringUtil import DrawStringUtil


def _CanvasDrawLineString_NULL_CANVAS_DRAW_LINE_STRING():
    return CanvasDrawLineString(0, 0)

lazy_static(CanvasDrawLineString, "NULL_CANVAS_DRAW_LINE_STRING", _CanvasDrawLineString_NULL_CANVAS_DRAW_LINE_STRING)

