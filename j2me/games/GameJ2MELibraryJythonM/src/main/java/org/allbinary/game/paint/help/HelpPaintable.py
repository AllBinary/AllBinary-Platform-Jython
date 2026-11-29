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
# package org.allbinary.game.paint.help

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.paint.Paintable import Paintable


@java_inherited_overloads
class HelpPaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Paintable, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("displayInfo", None)
        vars(self).setdefault("updateMyFontProcessor", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("anchor", 0)
        vars(self).setdefault("title", None)
        vars(self).setdefault("inputInfo", None)
        vars(self).setdefault("basicColor", None)
        vars(self).setdefault("titleBeginWidth", 0)
        vars(self).setdefault("beginWidthArray", None)
        vars(self).setdefault("charHeight", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.displayInfo = DisplayInfoSingleton.getInstance()
        self.updateMyFontProcessor = UpdateMyFontProcessor(self)
        self.myFontProcessor = self.updateMyFontProcessor
        self.anchor = Anchor.TOP_LEFT
        if "title" not in vars(self): self.title = None
        self.inputInfo = StringUtil.getInstance().getArrayInstance()
        if "basicColor" not in vars(self): self.basicColor = None
        if "titleBeginWidth" not in vars(self): self.titleBeginWidth = 0
        self.beginWidthArray = NullUtil.getInstance().NULL_INT_ARRAY
        if "charHeight" not in vars(self): self.charHeight = 0
    

    def __init__(self, title, backgroundBasicColor, basicColor):
        HelpPaintable._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(HelpPaintable, self).__init__()
        HelpPaintable._init_fields(self)
        self.title = title
        self.basicColor = basicColor
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.titleBeginWidth = (font.stringWidth(self.title) >> 1)
        self.charHeight = font.getHeight()
        size = len(self.inputInfo)
        for index in range(0, size):
            self.beginWidthArray[index] = (font.stringWidth(self.inputInfo[index]) >> 1)
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def setInputInfoP(self, inputInfo):
        self.inputInfo = inputInfo
        self.beginWidthArray = [0] * (len(self.inputInfo))
        self.myFontProcessor = self.updateMyFontProcessor
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        halfWidth = self.displayInfo.getLastHalfWidth()
        graphics.setColor(int(self.basicColor))
        graphics.drawString(self.title, halfWidth - self.titleBeginWidth, self.charHeight, self.anchor)
        size = len(self.inputInfo)
        for index in range(0, size):
            graphics.drawString(self.inputInfo[index], halfWidth - self.beginWidthArray[index], (index + 3) * self.charHeight, self.anchor)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringUtil import StringUtil


