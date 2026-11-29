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
from ab.org.allbinary.game.input.InputProcessor import InputProcessor


@java_inherited_overloads
class GameCanvasInputProcessor(InputProcessor):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("allBinaryGameCanvas", None)
        vars(self).setdefault("downGameKeyEventHandler", None)
        vars(self).setdefault("upGameKeyEventHandler", None)
        vars(self).setdefault("downKeyEventHandler", None)
        vars(self).setdefault("smallIntegerSingletonFactory", None)
        vars(self).setdefault("inputToGameKeyMapping", None)
        vars(self).setdefault("NONE", None)
        vars(self).setdefault("gameKeyEventFactory", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        from ab.org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
        from ab.org.allbinary.game.input.event.DownGameKeyEventHandler import DownGameKeyEventHandler
        from ab.org.allbinary.game.input.event.DownKeyEventHandler import DownKeyEventHandler
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        self.logUtil = LogUtil.getInstance()
        if "allBinaryGameCanvas" not in vars(self): self.allBinaryGameCanvas = None
        self.downGameKeyEventHandler = DownGameKeyEventHandler.getInstance()
        self.upGameKeyEventHandler = UpGameKeyEventHandler.getInstance()
        self.downKeyEventHandler = DownKeyEventHandler.getInstance()
        self.smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        self.inputToGameKeyMapping = PlatformInputMappingFactory.getInstance().getPersistentInputMappingInstance().getInputMapping()
        self.NONE = GameKeyFactory.getInstance().NONE
        self.gameKeyEventFactory = GameKeyEventFactory.getInstance()
    

    def __init__(self, allBinaryGameCanvas):
        GameCanvasInputProcessor._java_defaults(self)
        super(GameCanvasInputProcessor, self).__init__()
        GameCanvasInputProcessor._init_fields(self)
        self.allBinaryGameCanvas = allBinaryGameCanvas
        self.inputToGameKeyMapping.init(self.allBinaryGameCanvas)
    

    def keyPressedByDevice(self, keyCode, deviceId):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            gameKey = self.inputToGameKeyMapping.getInstanceForCanvas(self.allBinaryGameCanvas, keyCode)
            if gameKey != self.NONE:
                gameKeyEvent = self.gameKeyEventFactory.getInstanceForInput(self.allBinaryGameCanvas, gameKey)
                self.downGameKeyEventHandler.fireEvent(gameKeyEvent)
                self.downGameKeyEventHandler.getInstanceForDevice(deviceId).fireEvent(gameKeyEvent)
            else:
                self.logUtil.putF(unicode(StringMaker().append(self.gameInputStrings.NO_KEY).appendint(keyCode)), self, self.gameInputStrings.ADD_KEY_EVENT)
            keyCodeAsInteger = self.smallIntegerSingletonFactory.getAtNoThrow(keyCode)
            self.downKeyEventHandler.fireEventI(keyCodeAsInteger)
            self.downKeyEventHandler.getInstanceForDevice(deviceId).fireEventI(keyCodeAsInteger)
        except Exception as e:
            self.logUtil.put("Key Event Error", self, self.gameInputStrings.ADD_KEY_EVENT, e)
    

    def keyReleasedByDevice(self, canvas, keyCode, deviceId):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        self.removeGameKeyEvent(canvas, keyCode, deviceId, False)
    

    def removeGameKeyEvent(self, canvas, keyCode, deviceId, repeated):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            gameKey = self.inputToGameKeyMapping.getInstanceForCanvas(canvas, keyCode)
            if gameKey != self.NONE:
                gameKeyEventSourceInterface = canvas
                gameKeyEvent = self.gameKeyEventFactory.getInstanceForInput(gameKeyEventSourceInterface, gameKey)
                self.upGameKeyEventHandler.fireEvent(gameKeyEvent)
                self.upGameKeyEventHandler.getInstanceForDevice(deviceId).fireEvent(gameKeyEvent)
            else:
                self.logUtil.putF(unicode(StringMaker().append(self.gameInputStrings.NO_KEY).appendint(keyCode)), self, self.gameInputStrings.REMOVE_KEY_EVENT)
        except Exception as e:
            self.logUtil.put("Key Event Error", self, self.gameInputStrings.REMOVE_KEY_EVENT, e)
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface
# from org.allbinary.game.input.GameKeyFactory import GameKeyFactory
# from org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
# from org.allbinary.game.input.event.DownGameKeyEventHandler import DownGameKeyEventHandler
# from org.allbinary.game.input.event.DownKeyEventHandler import DownKeyEventHandler
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
# from org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker


