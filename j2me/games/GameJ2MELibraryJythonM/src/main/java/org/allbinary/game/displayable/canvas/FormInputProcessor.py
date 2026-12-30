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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.input.InputProcessor import InputProcessor


@java_inherited_overloads
class FormInputProcessor(InputProcessor):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("gameKeyEventFactory", None)
        vars(self).setdefault("downKeyEventHandler", None)
        vars(self).setdefault("upGameKeyEventHandler", None)
        vars(self).setdefault("inputFactory", None)
        vars(self).setdefault("platformKeyFactory", None)
        vars(self).setdefault("allBinaryGameCanvas", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        from ab.org.allbinary.game.input.PlatformKeyFactory import PlatformKeyFactory
        from ab.org.allbinary.game.input.event.DownKeyEventHandler import DownKeyEventHandler
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.gameKeyEventFactory = GameKeyEventFactory.getInstance()
        self.downKeyEventHandler = DownKeyEventHandler.getInstance()
        self.upGameKeyEventHandler = UpGameKeyEventHandler.getInstance()
        self.inputFactory = InputFactory.getInstance()
        self.platformKeyFactory = PlatformKeyFactory.getInstance()
        if "allBinaryGameCanvas" not in vars(self): self.allBinaryGameCanvas = None
    

    @java_hints(allBinaryGameCanvas="AllBinaryGameCanvas")
    def __init__(self, allBinaryGameCanvas):
        FormInputProcessor._java_defaults(self)
        super(FormInputProcessor, self).__init__()
        FormInputProcessor._init_fields(self)
        self.allBinaryGameCanvas = allBinaryGameCanvas
    

    @java_hints(keyCode="int", deviceId="int")
    def keyPressedByDevice(self, keyCode, deviceId):
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        try:
            PreLogUtil.put(unicode(StringMaker().append(self.inputFactory.KEY_CODE_LABEL).appendint(keyCode).append(CommonSeps.getInstance().SPACE).append(self.inputFactory.DEVICE_ID_LABEL).appendint(deviceId)), self, self.gameInputStrings.KEY_PRESSED)
            input = self.inputFactory.getInstanceById(keyCode)
            gameKeyEvent = self.gameKeyEventFactory.getInstanceForInput(self.allBinaryGameCanvas, input)
            self.downKeyEventHandler.fireEventForGameKeyEvent(gameKeyEvent)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.gameInputStrings.ADD_KEY_EVENT, e)
    

    @java_hints(canvas="Canvas", keyCode="int", deviceId="int")
    def keyReleasedByDevice(self, canvas, keyCode, deviceId):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        try:
            input = self.inputFactory.getInstanceById(keyCode)
            if self.platformKeyFactory.isEnter(input):
                PreLogUtil.put(unicode(StringMaker().append(self.inputFactory.KEY_CODE_LABEL).appendint(keyCode).append(CommonSeps.getInstance().SPACE).append(self.inputFactory.DEVICE_ID_LABEL).appendint(deviceId)), self, self.gameInputStrings.KEY_RELEASED)
                gameKey = GameKeyFactory.getInstance().KEY_NUM0
                gameKeyEventSourceInterface = canvas
                gameKeyEvent = self.gameKeyEventFactory.getInstanceForInput(gameKeyEventSourceInterface, gameKey)
                self.upGameKeyEventHandler.fireEvent(gameKeyEvent)
                self.upGameKeyEventHandler.getInstanceForDevice(deviceId).fireEvent(gameKeyEvent)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.gameInputStrings.ADD_KEY_EVENT, e)
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface
# from org.allbinary.game.input.GameKeyFactory import GameKeyFactory
# from org.allbinary.game.input.Input import Input
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.game.input.PlatformKeyFactory import PlatformKeyFactory
# from org.allbinary.game.input.event.DownKeyEventHandler import DownKeyEventHandler
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings


