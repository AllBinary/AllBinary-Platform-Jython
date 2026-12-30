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
# package org.allbinary.game.score.displayable

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.displayable.canvas.GameCommandCanvas import GameCommandCanvas
from ab.org.allbinary.game.score.HighScoresResultsListener import HighScoresResultsListener


@java_inherited_overloads
class HighScoresCanvas(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(GameCommandCanvas, HighScoresResultsListener))
    NAME = "HighScoresCanvas"
    def _java_defaults(self):
        vars(self).setdefault("paintable", None)
        vars(self).setdefault("highScoreCommandsFactory", None)
        vars(self).setdefault("waitPaintable", None)
        vars(self).setdefault("highScoresPaintable", None)
        vars(self).setdefault("highScoresFactoryInterface", None)
        vars(self).setdefault("colorFillPaintable", None)
        vars(self).setdefault("highScoresHelper", None)
        vars(self).setdefault("gameInfo", None)
        vars(self).setdefault("highScoresCanvasInputProcessor", None)
        vars(self).setdefault("currentCommand", None)
        vars(self).setdefault("hasPainted", False)

    def _init_fields(self):
        from ab.org.allbinary.game.score.HighScoreCommandsFactory import HighScoreCommandsFactory
        from ab.org.allbinary.game.score.HighScoresHelperBase import HighScoresHelperBase
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.graphics.paint.SimpleTextPaintable import SimpleTextPaintable
        self.paintable = NullPaintable.getInstance()
        self.highScoreCommandsFactory = HighScoreCommandsFactory.getInstance()
        self.waitPaintable = SimpleTextPaintable(self.commonStrings.PLEASE_WAIT_FOR_SERVER, BasicColorFactory.getInstance().WHITE)
        if "highScoresPaintable" not in vars(self): self.highScoresPaintable = None
        if "highScoresFactoryInterface" not in vars(self): self.highScoresFactoryInterface = None
        if "colorFillPaintable" not in vars(self): self.colorFillPaintable = None
        self.highScoresHelper = HighScoresHelperBase()
        if "gameInfo" not in vars(self): self.gameInfo = None
        if "highScoresCanvasInputProcessor" not in vars(self): self.highScoresCanvasInputProcessor = None
        self.currentCommand = self.highScoreCommandsFactory.HIGH_SCORE_COMMANDS[0]
        self.hasPainted = False
    

    @java_hints(commandListener="CommandListener", allBinaryGameLayerManager="AllBinaryGameLayerManager", gameInfo="GameInfo", paintable="HighScoresPaintable", highScoresFactoryInterface="HighScoresFactoryInterface", highScoresCanvasInputProcessorFactoryInterface="HighScoresCanvasInputProcessorFactoryInterface")
    def __init__(self, commandListener, allBinaryGameLayerManager, gameInfo, paintable, highScoresFactoryInterface, highScoresCanvasInputProcessorFactoryInterface):
        HighScoresCanvas._java_defaults(self)
        from ab.org.allbinary.game.score.displayable.HighScoreRunnable import HighScoreRunnable
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.paint.ColorFillPaintableFactory import ColorFillPaintableFactory
        from ab.org.allbinary.game.score.HighScoresCanvasInputProcessorFactoryInterface import HighScoresCanvasInputProcessorFactoryInterface
        from ab.org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
        from ab.org.allbinary.game.score.HighScoresPaintable import HighScoresPaintable
        from ab.org.allbinary.game.score.NoHighScoresFactory import NoHighScoresFactory
        from ab.org.allbinary.thread.SecondaryThreadPool import SecondaryThreadPool
        super(HighScoresCanvas, self).__init__(commandListener, HighScoresCanvas.NAME, allBinaryGameLayerManager.getBackgroundBasicColor(), allBinaryGameLayerManager.getForegroundBasicColor())
        HighScoresCanvas._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.highScoresPaintable = paintable
        self.highScoresFactoryInterface = highScoresFactoryInterface
        self.highScoresCanvasInputProcessor = highScoresCanvasInputProcessorFactoryInterface.getInstance(self)
        self.gameInfo = gameInfo
        self.waitPaintable.setBasicColorP(allBinaryGameLayerManager.getForegroundBasicColor())
        self.getHighScoresPaintable().setBasicColorP(allBinaryGameLayerManager.getForegroundBasicColor())
        self.colorFillPaintable = ColorFillPaintableFactory.getInstance().getInstance(allBinaryGameLayerManager.getBackgroundBasicColor(), False)
        if len(self.highScoresHelper.getHighScoresArray()) == len(NoHighScoresFactory.getInstance().NO_HIGH_SCORES):
            self.setPaintable(self.waitPaintable)
        else:
            self.logUtil.putF("Show HighScores that are already loaded", self, self.commonStrings.CONSTRUCTOR)
            self.updateCommand(self.currentCommand)
            self.setPaintable(self.getHighScoresPaintable())
        SecondaryThreadPool.getInstance().runTask(HighScoreRunnable(self))
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        self.removeAllCommands()
        self.addCommand(GameCommandsFactory.getInstance().CLOSE_AND_SHOW_GAME_CANVAS)
        self.setCommandListener(cmdListener)
    

    def open(self):
        java_super_call(super(HighScoresCanvas, self), "open")
        self.highScoresCanvasInputProcessor.open()
    

    # throws Exception
    def close(self):
        java_super_call(super(HighScoresCanvas, self), "close")
        self.highScoresCanvasInputProcessor.close()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.colorFillPaintable.paint(graphics)
        self.paintable.paint(graphics)
        if self.waitPaintable is not self.paintable:
            self.highScoresCanvasInputProcessor.paint(graphics)
        java_super_call(super(HighScoresCanvas, self), "paint", graphics)
        self.hasPainted = True
    

    def executeUpdate(self):
        try:
            self.highScoresFactoryInterface.fetchHighScores(self.getGameInfo(), self)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.UPDATE, e)
    

    def getHighScoresPaintable(self):
        from ab.org.allbinary.game.score.HighScoresPaintable import HighScoresPaintable
        return self.highScoresPaintable
    

    @java_hints(highScoresArray="list[HighScores]")
    def setHighScoresArray(self, highScoresArray):
        from ab.org.allbinary.game.score.HighScores import HighScores
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            if highScoresArray is not None:
                self.logUtil.putF(unicode(StringMaker().append(self.commonStrings.START).appendint(len(highScoresArray))), self, "setHighScoresArray")
            else:
                self.logUtil.putF(self.commonStrings.START, self, "setHighScoresArray")
            self.highScoresHelper.setHighScoresArray(highScoresArray)
            self.updateCommand(self.currentCommand)
            self.setPaintable(self.getHighScoresPaintable())
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.UPDATE, e)
    

    # throws Exception
    @java_hints(command="Command")
    def updateCommand(self, command):
        from ab.javax.microedition.lcdui.Command import Command
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        from ab.org.allbinary.game.score.HighScores import HighScores
        from ab.org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(self.commonStrings.START).append(self.stringUtil.toString(command))), self, self.commonStrings.UPDATE)
        gameCommandsFactory = GameCommandsFactory.getInstance()
        if self.highScoreCommandsFactory.isHighScoreCommand(command):
            index = self.highScoreCommandsFactory.getIndex(command)
            nextIndex = (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            highScoresArray = self.highScoresHelper.getHighScoresArray()
            if nextIndex >= len(highScoresArray):
                nextIndex = 0
            if len(highScoresArray) > 0:
                self.getHighScoresPaintable().setHighScores(highScoresArray[index])
            else:
                self.getHighScoresPaintable().setHighScores(NullHighScoresSingletonFactory.getInstance())
            if index != nextIndex:
                self.removeAllCommands()
                self.addCommand(gameCommandsFactory.CLOSE_AND_SHOW_GAME_CANVAS)
                self.addCommand(self.highScoreCommandsFactory.HIGH_SCORE_COMMANDS[nextIndex])
        self.currentCommand = command
        self.close()
        java_super_call(super(HighScoresCanvas, self), "initMenu")
        self.open()
        self.repaintBehavior.onChangeRepaint(self)
    

    def getGameInfo(self):
        from ab.org.allbinary.game.GameInfo import GameInfo
        return self.gameInfo
    

    @java_hints(paintable="Paintable")
    def setPaintable(self, paintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.paintable = paintable
        self.repaintBehavior.onChangeRepaint(self)
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.paint.ColorFillBasePaintable import ColorFillBasePaintable
# from org.allbinary.game.paint.ColorFillPaintableFactory import ColorFillPaintableFactory
# from org.allbinary.game.score.HighScoreCommandsFactory import HighScoreCommandsFactory
# from org.allbinary.game.score.HighScores import HighScores
# from org.allbinary.game.score.HighScoresCanvasInputProcessor import HighScoresCanvasInputProcessor
# from org.allbinary.game.score.HighScoresCanvasInputProcessorFactoryInterface import HighScoresCanvasInputProcessorFactoryInterface
# from org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
# from org.allbinary.game.score.HighScoresHelperBase import HighScoresHelperBase
# from org.allbinary.game.score.HighScoresPaintable import HighScoresPaintable
# from org.allbinary.game.score.NoHighScoresFactory import NoHighScoresFactory
# from org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.graphics.paint.SimpleTextPaintable import SimpleTextPaintable
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.SecondaryThreadPool import SecondaryThreadPool


