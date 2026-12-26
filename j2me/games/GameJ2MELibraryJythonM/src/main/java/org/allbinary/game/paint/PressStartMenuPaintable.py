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
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.paint.Paintable import Paintable


@java_inherited_overloads
class PressStartMenuPaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Paintable, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("displayInfo", None)
        vars(self).setdefault("PRESS_START", None)
        vars(self).setdefault("KEY_START", None)
        vars(self).setdefault("MENU_START", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("startString", None)
        vars(self).setdefault("timeDelayHelper", None)
        vars(self).setdefault("flash", False)
        vars(self).setdefault("anchor", 0)
        vars(self).setdefault("beginWidth", 0)
        vars(self).setdefault("line", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.displayInfo = DisplayInfoSingleton.getInstance()
        self.PRESS_START = "Press Screen To Start"
        self.KEY_START = "Press or Click F2 To Begin"
        self.MENU_START = "Press Start From The Menu To Begin"
        self.myFontProcessor = UpdateMyFontProcessor(self)
        self.startString = StringUtil.getInstance().EMPTY_STRING
        self.timeDelayHelper = TimeDelayHelper(1100)
        if "flash" not in vars(self): self.flash = False
        self.anchor = Anchor.TOP_LEFT
        if "beginWidth" not in vars(self): self.beginWidth = 0
        if "line" not in vars(self): self.line = 0
    

    def __init__(self):
        PressStartMenuPaintable._java_defaults(self)
        from ab.org.allbinary.AppletUtil import AppletUtil
        from ab.org.allbinary.input.motion.button.TouchScreenFactory import TouchScreenFactory
        super(PressStartMenuPaintable, self).__init__()
        PressStartMenuPaintable._init_fields(self)
        if java_predicate(TouchScreenFactory.getInstance(), "isTouch"):
            self.startString = self.PRESS_START
        elif AppletUtil.isAppletLoader(self):
            self.startString = self.KEY_START
        else:
            self.startString = self.MENU_START
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.beginWidth = (graphics.getFont().stringWidth(self.startString) >> 1)
        self.line = (4 * MyFontProcessor.defaultCharWidth(font)) + (font.getHeight() >> 1)
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        if java_predicate(self.timeDelayHelper, "isTimeTNT"):
            if java_predicate(self, "isFlash"):
                self.setFlash(False)
            else:
                self.setFlash(True)
        if java_predicate(self, "isFlash"):
            self.myFontProcessor.process(graphics)
            graphics.drawString(self.startString, self.displayInfo.getLastHalfWidth() - self.beginWidth, self.displayInfo.getLastHeight() - self.line, self.anchor)
    

    @java_hints(flash="bool")
    def setFlash(self, flash):
        self.flash = flash
    

    def isFlash(self):
        return self.flash
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.AppletUtil import AppletUtil
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.input.motion.button.TouchScreenFactory import TouchScreenFactory
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


