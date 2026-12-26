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
# package org.allbinary.game.score

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.color.ColorChangeListener import ColorChangeListener
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.paint.Paintable import Paintable


@java_inherited_overloads
class HighScoresPaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Paintable, ColorChangeListener, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("displayInfoSingleton", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("basicColor", None)
        vars(self).setdefault("highScores", None)
        vars(self).setdefault("anchor", 0)
        vars(self).setdefault("charHeight", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        self.displayInfoSingleton = DisplayInfoSingleton.getInstance()
        self.myFontProcessor = UpdateMyFontProcessor(self)
        self.basicColor = BasicColorFactory.getInstance().WHITE
        self.highScores = NullHighScoresSingletonFactory.getInstance()
        self.anchor = Anchor.TOP_LEFT
        if "charHeight" not in vars(self): self.charHeight = 0
    

    def __init__(self):
        HighScoresPaintable._java_defaults(self)
        super(HighScoresPaintable, self).__init__()
        HighScoresPaintable._init_fields(self)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.charHeight = font.getHeight()
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.graphics.color.ColorChangeEvent import ColorChangeEvent
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        colorChangeEvent = eventObject
        self.basicColor = colorChangeEvent.getBasicColorP()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.myFontProcessor.process(graphics)
        width = self.displayInfoSingleton.getLastWidth()
        height = self.displayInfoSingleton.getLastHeight()
        graphics.setColor(int(self.getBasicColorP()))
        heading = self.highScores.getHeading()
        topScoresWidth = (graphics.getFont().stringWidth(heading) >> 1)
        charHeight = self.charHeight
        graphics.drawString(heading, (_jw if [_jw for _jw in ((int(width) >> (int(1) & 31)) - topScoresWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), charHeight, self.anchor)
        graphics.drawString(self.highScores.getColumnOneHeading(), 10, (_jw if [_jw for _jw in (charHeight * 3,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor)
        columnTwoHeading = self.highScores.getColumnTwoHeading()
        columnTwoHeadingWidth = graphics.getFont().stringWidth(columnTwoHeading)
        graphics.drawString(columnTwoHeading, (_jw if [_jw for _jw in (width - 10 - columnTwoHeadingWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (charHeight * 3,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor)
        index = 4
        largestSecondColumnWidth = columnTwoHeadingWidth
        list_ = self.highScores.getList()
        size = list_.size()
        vectorIndex = 0
        highScore = None
        while vectorIndex < size and (_jw if [_jw for _jw in (charHeight * index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < (_jw if [_jw for _jw in (height - (charHeight * 2),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            highScore = list_.objectArray[vectorIndex]
            nextScoreWidth = graphics.getFont().stringWidth(highScore.getScoreString())
            if nextScoreWidth > largestSecondColumnWidth:
                largestSecondColumnWidth = nextScoreWidth
            vectorIndex = vectorIndex + 1 if vectorIndex != 2147483647 else -2147483648
        vectorIndex = 0
        while vectorIndex < size and (_jw if [_jw for _jw in (charHeight * index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < (_jw if [_jw for _jw in (height - (charHeight * 2),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            highScore = list_.objectArray[vectorIndex]
            graphics.drawString(highScore.getName(), 10, (_jw if [_jw for _jw in (charHeight * index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor)
            graphics.drawString(highScore.getScoreString(), (_jw if [_jw for _jw in (width - 10 - largestSecondColumnWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (charHeight * index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor)
            index = index + 1 if index != 2147483647 else -2147483648
            vectorIndex = vectorIndex + 1 if vectorIndex != 2147483647 else -2147483648
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.basicColor = basicColor
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.basicColor
    

    @java_hints(highScores="HighScores")
    def setHighScores(self, highScores):
        self.highScores = highScores
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.color.ColorChangeEvent import ColorChangeEvent
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.util.BasicArrayList import BasicArrayList
from ab.org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory


