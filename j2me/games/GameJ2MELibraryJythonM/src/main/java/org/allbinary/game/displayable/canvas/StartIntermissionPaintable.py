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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.paint.InitUpdatePaintable import InitUpdatePaintable


@java_inherited_overloads
class StartIntermissionPaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(InitUpdatePaintable, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("fontDebugFactory", None)
        vars(self).setdefault("basicSetColorUtil", None)
        vars(self).setdefault("gameCanvas", None)
        vars(self).setdefault("stringArray", None)
        vars(self).setdefault("fontSize", 0)
        vars(self).setdefault("font", None)
        vars(self).setdefault("lastWidth", None)
        vars(self).setdefault("updateMyFontProcessor", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("basicColor", None)
        vars(self).setdefault("color", 0)
        vars(self).setdefault("lineYOffsetArray", None)
        vars(self).setdefault("hasChanged", False)
        vars(self).setdefault("anchor", 0)
        vars(self).setdefault("fontHeightP", 0)
        vars(self).setdefault("BEGIN_LEVEL", None)
        vars(self).setdefault("EMPTY_STRING", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil
        from ab.org.allbinary.graphics.font.FontDebugFactory import FontDebugFactory
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.fontDebugFactory = FontDebugFactory.getInstance()
        self.basicSetColorUtil = BasicColorSetUtil.getInstance()
        if "gameCanvas" not in vars(self): self.gameCanvas = None
        if "stringArray" not in vars(self): self.stringArray = None
        if "fontSize" not in vars(self): self.fontSize = 0
        if "font" not in vars(self): self.font = None
        if "lastWidth" not in vars(self): self.lastWidth = None
        self.updateMyFontProcessor = UpdateMyFontProcessor(self)
        self.myFontProcessor = self.updateMyFontProcessor
        self.basicColor = BasicColorFactory.getInstance().BLACK
        if "color" not in vars(self): self.color = 0
        self.lineYOffsetArray = NullUtil.getInstance().NULL_INT_ARRAY
        self.hasChanged = True
        self.anchor = Anchor.TOP_LEFT
        if "fontHeightP" not in vars(self): self.fontHeightP = 0
        self.BEGIN_LEVEL = "Begin Level "
        self.EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
    

    def __init__(self, gameCanvas, stringArray, basicColor, font):
        StartIntermissionPaintable._java_defaults(self)
        from ab.javax.microedition.lcdui.Font import Font
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(StartIntermissionPaintable, self).__init__()
        StartIntermissionPaintable._init_fields(self)
        self.gameCanvas = gameCanvas
        self.stringArray = stringArray
        self.lastWidth = [0] * (len(self.stringArray))
        self.setBasicColorP(basicColor)
        self.color = int(basicColor)
        self.fontSize = font.getSize()
        self.font = font
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.fontHeightP = font.getHeight()
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        self.myFontProcessor.process(graphics)
        existingFont = graphics.getFont()
        self.fontDebugFactory.setFont(self.font, graphics)
        displayInfo = DisplayInfoSingleton.getInstance()
        self.basicSetColorUtil.setBasicColorP3(graphics, self.basicColor, self.color)
        beginWidth = 0
        for index in range(len(self.lineYOffsetArray) - 1, 0 - 1, -1):
            if self.hasChanged:
                self.lastWidth[index] = (graphics.getFont().stringWidth(self.stringArray[index]) >> 1)
            beginWidth = self.lastWidth[index]
            graphics.drawString(self.stringArray[index], displayInfo.getLastHalfWidth() - beginWidth, displayInfo.getLastHalfHeight() - self.lineYOffsetArray[index], self.anchor)
        self.hasChanged = False
        self.fontDebugFactory.setFont(existingFont, graphics)
    

    def update(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        level = self.gameCanvas.getLayerManager().getGameInfo().getCurrentLevel()
        self.stringArray[0] = unicode(StringMaker().append(self.BEGIN_LEVEL).appendint(level))
        for index in range(len(self.stringArray) - 1, 1 - 1, -1):
            self.stringArray[index] = self.EMPTY_STRING
    

    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.basicColor = basicColor
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.basicColor
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.FontDebugFactory import FontDebugFactory
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


