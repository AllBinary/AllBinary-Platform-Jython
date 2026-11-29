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
# package org.allbinary.game.input.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameKeyEventFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.TOUCH_BUTTON_SOURCE_ID = 2
        self.MOTION_GESTURE_SOURCE_ID = 3
        self.MAX_SOURCES = 4
        self.ARRAY = [[None] * (InputFactory.getInstance().MAX) for _ in range(self.MAX_SOURCES)]
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if GameKeyEventFactory.instance == NullUtil.getInstance().NULL_OBJECT:
            GameKeyEventFactory.instance = GameKeyEventFactory()
        return GameKeyEventFactory.instance
    

    def __init__(self):
        GameKeyEventFactory._init_fields(self)
    

    def init(self):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        nullUtil = NullUtil.getInstance()
        size = InputFactory.getInstance().MAX
        index = self.MAX_SOURCES
        while True:
            index = index - 1
            if not (index >= 0): break
            index2 = size
            while True:
                index2 = index2 - 1
                if not (index2 >= 0): break
                self.ARRAY[index][index2] = GameKeyEvent.createEvent(nullUtil.NULL_OBJECT, index, index2)
    

    # throws Exception
    def getInstanceForKey(self, anyType, key):
        from ab.org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface
        gameKeyEvent = self.ARRAY[anyType.getSourceId()][key]
        return gameKeyEvent
    

    # throws Exception
    def getInstanceForInput(self, anyType, input):
        from ab.org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface
        from ab.org.allbinary.game.input.Input import Input
        gameKeyEvent = self.ARRAY[anyType.getSourceId()][input.getId()]
        return gameKeyEvent
# from org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface
# from org.allbinary.game.input.Input import Input
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _GameKeyEventFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(GameKeyEventFactory, "instance", _GameKeyEventFactory_instance)

