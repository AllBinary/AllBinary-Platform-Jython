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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput


@java_inherited_overloads
class HighScoresCanvasInputProcessor(PlayerGameInput):
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("highScoresCanvas", None)

    def _init_fields(self):
        if "highScoresCanvas" not in vars(self): self.highScoresCanvas = None
    

    @java_hints(highScoresCanvas="HighScoresCanvas")
    def __init__(self, highScoresCanvas):
        HighScoresCanvasInputProcessor._java_defaults(self)
        from ab.org.allbinary.game.score.displayable.HighScoresCanvas import HighScoresCanvas
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(HighScoresCanvasInputProcessor, self).__init__(BasicArrayListD(), BasicArrayListD(), -1)
        HighScoresCanvasInputProcessor._init_fields(self)
        self.highScoresCanvas = highScoresCanvas
    

    def open(self):
        pass
    

    def close(self):
        pass
    

    @java_hints(gameKeyEvent="GameKeyEvent")
    def onPressGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return HighScoresCanvasInputProcessor.__dict__["_onPressGameKeyEvent_unlocked"].__get__(self, HighScoresCanvasInputProcessor)(gameKeyEvent)

    @java_hints(gameKeyEvent="GameKeyEvent")
    def _onPressGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        java_super_call(super(HighScoresCanvasInputProcessor, self), "onPressGameKeyEvent", gameKeyEvent)
        self.update()
    

    @java_hints(gameKeyEvent="GameKeyEvent")
    def onDownGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return HighScoresCanvasInputProcessor.__dict__["_onDownGameKeyEvent_unlocked"].__get__(self, HighScoresCanvasInputProcessor)(gameKeyEvent)

    @java_hints(gameKeyEvent="GameKeyEvent")
    def _onDownGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        java_super_call(super(HighScoresCanvasInputProcessor, self), "onDownGameKeyEvent", gameKeyEvent)
        self.update()
    

    @java_hints(gameKeyEvent="GameKeyEvent")
    def onUpGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return HighScoresCanvasInputProcessor.__dict__["_onUpGameKeyEvent_unlocked"].__get__(self, HighScoresCanvasInputProcessor)(gameKeyEvent)

    @java_hints(gameKeyEvent="GameKeyEvent")
    def _onUpGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        java_super_call(super(HighScoresCanvasInputProcessor, self), "onUpGameKeyEvent", gameKeyEvent)
        self.update()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def getHighScoresCanvas(self):
        from ab.org.allbinary.game.score.displayable.HighScoresCanvas import HighScoresCanvas
        return self.highScoresCanvas
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.score.displayable.HighScoresCanvas import HighScoresCanvas
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


