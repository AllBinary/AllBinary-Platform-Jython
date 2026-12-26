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
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.game.score.HighScoresCanvasInputProcessor import HighScoresCanvasInputProcessor


@java_inherited_overloads
class HighScoresCanvasLevelChangeInputProcessor(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(HighScoresCanvasInputProcessor, UpdateMyFontInterface))
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("displayInfoSingleton", None)
        vars(self).setdefault("INSTRUCTIONS", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("anchor", 0)
        vars(self).setdefault("fontHeight", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        self.displayInfoSingleton = DisplayInfoSingleton.getInstance()
        self.INSTRUCTIONS = "(Right = Next Track, Left = Previous Track)"
        self.myFontProcessor = UpdateMyFontProcessor(self)
        self.anchor = Anchor.TOP_LEFT
        self.fontHeight = 0
    

    @java_hints(highScoresCanvas="HighScoresCanvas")
    def __init__(self, highScoresCanvas):
        HighScoresCanvasLevelChangeInputProcessor._java_defaults(self)
        from ab.org.allbinary.game.score.displayable.HighScoresCanvas import HighScoresCanvas
        super(HighScoresCanvasLevelChangeInputProcessor, self).__init__(highScoresCanvas)
        HighScoresCanvasLevelChangeInputProcessor._init_fields(self)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.fontHeight = font.getHeight()
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def open(self):
        from ab.org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
        GameKeyEventHandler.getInstance().addListener(self)
    

    def close(self):
        from ab.org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
        GameKeyEventHandler.getInstance().removeListener(self)
    

    def update(self):
        with self._lock:
            return HighScoresCanvasLevelChangeInputProcessor.__dict__["_update_unlocked"].__get__(self, HighScoresCanvasLevelChangeInputProcessor)()

    def _update_unlocked(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.input.event.GameKeyEventUtil import GameKeyEventUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = self.getGameKeyEventList()
        size = list_.size()
        for index in range(0, size):
            anyType = list_.objectArray[index]
            key = GameKeyEventUtil.getKey(anyType)
            if key == Canvas.RIGHT:
                self.getHighScoresCanvas().getGameInfo().nextGameLevel()
            elif key == Canvas.LEFT:
                self.getHighScoresCanvas().getGameInfo().previousGameLevel()
            self.getHighScoresCanvas().executeUpdate()
        list_.clear()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        width = self.displayInfoSingleton.getLastWidth()
        topScoresWidth = (graphics.getFont().stringWidth(self.INSTRUCTIONS) >> 1)
        graphics.drawString(self.INSTRUCTIONS, (_jw if [_jw for _jw in ((int(width) >> (int(1) & 31)) - topScoresWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (self.fontHeight * 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor)
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
# from org.allbinary.game.input.event.GameKeyEventUtil import GameKeyEventUtil
# from org.allbinary.game.score.displayable.HighScoresCanvas import HighScoresCanvas
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.util.BasicArrayList import BasicArrayList


