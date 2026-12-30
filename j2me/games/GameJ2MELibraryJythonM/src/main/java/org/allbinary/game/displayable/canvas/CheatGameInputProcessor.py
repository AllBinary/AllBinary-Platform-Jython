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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput


@java_inherited_overloads
class CheatGameInputProcessor(PlayerGameInput):
    inputProcessor = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("PROCESS_GAME", None)
        vars(self).setdefault("gameCanvas", None)
        vars(self).setdefault("gameKeyFactory", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        self.PROCESS_GAME = "processGame"
        if "gameCanvas" not in vars(self): self.gameCanvas = None
        self.gameKeyFactory = GameKeyFactory.getInstance()
    

    @java_hints(gameCanvas="AllBinaryGameCanvas")
    def __init__(self, gameCanvas):
        CheatGameInputProcessor._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(CheatGameInputProcessor, self).__init__(BasicArrayListD(), BasicArrayListD(), -1)
        CheatGameInputProcessor._init_fields(self)
        self.gameCanvas = gameCanvas
    

    def update(self):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.game.input.event.GameKeyEventUtil import GameKeyEventUtil
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        with java_monitor(self.lockObject):
            try:
                gameLayerManager = self.gameCanvas.getLayerManager()
                list_ = self.getGameKeyEventList()
                size = list_.size()
                for index in range(0, size):
                    anyType = list_.objectArray[index]
                    key = GameKeyEventUtil.getKey(anyType)
                    if key == self.gameKeyFactory.LEVEL_DOWN.getId():
                        CheatGameInputProcessor.inputProcessor.strafeLeft()
                        break
                    elif key == self.gameKeyFactory.LEVEL_UP.getId():
                        CheatGameInputProcessor.inputProcessor.strafeRight()
                        break
                    if key == self.gameKeyFactory.LEFT.getId():
                        CheatGameInputProcessor.inputProcessor.left()
                        break
                    elif key == self.gameKeyFactory.RIGHT.getId():
                        CheatGameInputProcessor.inputProcessor.right()
                        break
                    elif key == self.gameKeyFactory.UP.getId():
                        CheatGameInputProcessor.inputProcessor.up()
                        break
                    elif key == self.gameKeyFactory.DOWN.getId():
                        CheatGameInputProcessor.inputProcessor.down()
                        break
                    elif key == self.gameKeyFactory.KEY_NUM1.getId():
                        CheatGameInputProcessor.inputProcessor.special1(gameLayerManager, GameKeyEvent.NONE)
                        break
                    elif key == self.gameKeyFactory.KEY_NUM3.getId():
                        CheatGameInputProcessor.inputProcessor.special2(gameLayerManager, GameKeyEvent.NONE)
                        break
                list_.clear()
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.UPDATE, e)
# from org.allbinary.game.input.GameKeyFactory import GameKeyFactory
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.GameKeyEventUtil import GameKeyEventUtil
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.special.SpecialGameInputFactory import SpecialGameInputFactory
# from org.allbinary.game.layer.special.SpecialGameInputInterface import SpecialGameInputInterface
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _CheatGameInputProcessor_inputProcessor():
    from ab.org.allbinary.game.layer.special.SpecialGameInputFactory import SpecialGameInputFactory
    from ab.org.allbinary.game.layer.special.SpecialGameInputInterface import SpecialGameInputInterface
    return SpecialGameInputFactory.NO_SPECIAL_GAME_INPUT

lazy_static(CheatGameInputProcessor, "inputProcessor", _CheatGameInputProcessor_inputProcessor)

