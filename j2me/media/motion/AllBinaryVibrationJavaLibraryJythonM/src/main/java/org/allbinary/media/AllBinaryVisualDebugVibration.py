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
# package org.allbinary.media

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.media.AllBinaryVibrationME import AllBinaryVibrationME


@java_inherited_overloads
class AllBinaryVisualDebugVibration(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AllBinaryVibrationME, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("displayInfoSingleton", None)
        vars(self).setdefault("timeDelayHelper", None)
        vars(self).setdefault("VIBRATING", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("anchor", 0)
        vars(self).setdefault("width", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.displayInfoSingleton = DisplayInfoSingleton.getInstance()
        self.timeDelayHelper = TimeDelayHelper(2147483647)
        self.VIBRATING = "Vibrating"
        self.myFontProcessor = UpdateMyFontProcessor(self)
        self.anchor = Anchor.TOP_LEFT
        if "width" not in vars(self): self.width = 0

    def __init__(self):
        AllBinaryVisualDebugVibration._java_defaults(self)
        super(AllBinaryVisualDebugVibration, self).__init__()
        AllBinaryVisualDebugVibration._init_fields(self)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.width = font.stringWidth(self.VIBRATING)
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    @java_hints(duration="int", type_="int", volume="int")
    def vibrate(self, duration, type_, volume):
        self.timeDelayHelper.delay = duration
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        if java_predicate(self.timeDelayHelper, "isTimeTNT"):
            self.timeDelayHelper.delay = 2147483647
            self.myFontProcessor.process(graphics)
            graphics.drawString(self.VIBRATING, self.displayInfoSingleton.getLastHalfWidth() - (int(self.width) >> (int(1) & 31)), 0, self.anchor)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


