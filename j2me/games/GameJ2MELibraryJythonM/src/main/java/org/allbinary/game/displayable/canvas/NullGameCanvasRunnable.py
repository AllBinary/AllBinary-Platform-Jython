# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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

from ab.java.lang.JavaThread import JavaThread
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface


class NullGameCanvasRunnable(GameCanvasRunnableInterface):
    NULL_GAME_CANVAS_RUNNABLE = None

    def _init_fields(self):
        from ab.org.allbinary.game.state.GameStateFactory import GameStateFactory
        self.gameStateFactory = GameStateFactory.getInstance()

    def __init__(self):
        NullGameCanvasRunnable._init_fields(self)
    

    def getTitle(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    def isInitialized(self):
        return False
    

    def isPaused(self):
        return False
    

    def unPause(self):
        pass
    

    def pause(self):
        pass
    

    def isHighScoreSubmitted(self):
        return False
    

    # throws Exception
    def setHighScoreSubmitted(self, highScoreSubmitted):
        pass
    

    # throws Exception
    def processGameOver(self):
        pass
    

    def isGameOver(self):
        return False
    

    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        pass
    

    # throws Exception
    def getCurrentStateHashtable(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return StdUtil.getInstance().NULL_TABLE
    

    # throws Exception
    def getLoadStateHashtable(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return StdUtil.getInstance().NULL_TABLE
    

    # throws Exception
    def setLoadStateHashtable(self, hashtable):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        pass
    

    def getType(self):
        return -1
    

    # throws Exception
    def setGameState(self, gameState):
        from ab.org.allbinary.game.state.GameState import GameState
        pass
    

    def getGameState(self):
        from ab.org.allbinary.game.state.GameState import GameState
        return self.gameStateFactory.NO_GAME_STATE
    

    def itemStateChanged(self, item):
        from ab.javax.microedition.lcdui.Item import Item
        pass
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def isRunning(self):
        return False
    

    def setRunning(self, isRunning):
        pass
    

    # throws Exception
    def setThread(self, thread):
        pass
    

    def run(self):
        pass
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Item import Item
# from org.allbinary.game.state.GameState import GameState
# from org.allbinary.game.state.GameStateFactory import GameStateFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.ABHashtable import ABHashtable


def _NullGameCanvasRunnable_NULL_GAME_CANVAS_RUNNABLE():
    return NullGameCanvasRunnable()

lazy_static(NullGameCanvasRunnable, "NULL_GAME_CANVAS_RUNNABLE", _NullGameCanvasRunnable_NULL_GAME_CANVAS_RUNNABLE)

