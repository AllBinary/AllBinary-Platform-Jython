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
# package org.allbinary.game.input.motion.action

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.input.CompleteMotionGestureInputEvent import CompleteMotionGestureInputEvent
from ab.org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface


@java_inherited_overloads
class GameKeyCompleteMotionGestureInputEvent(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CompleteMotionGestureInputEvent, GameKeyEventSourceInterface))
    def _java_defaults(self):
        vars(self).setdefault("gameKeyEventFactory", None)
        vars(self).setdefault("SOURCE_ID", 0)
        vars(self).setdefault("gameKey", None)
        vars(self).setdefault("gameKeyEvent", None)
        vars(self).setdefault("inputToGameKeyMapping", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        self.gameKeyEventFactory = GameKeyEventFactory.getInstance()
        self.SOURCE_ID = self.gameKeyEventFactory.MOTION_GESTURE_SOURCE_ID
        self.gameKey = GameKey.NULL_GAME_KEY
        self.gameKeyEvent = GameKeyEvent.NONE
        if "inputToGameKeyMapping" not in vars(self): self.inputToGameKeyMapping = None
    

    @java_hints(name="str", motionGestureInput="MotionGestureInput", inputToGameKeyMapping="InputToGameKeyMapping")
    def __init__(self, name, motionGestureInput, inputToGameKeyMapping):
        GameKeyCompleteMotionGestureInputEvent._java_defaults(self)
        from ab.org.allbinary.game.input.motion.action.GameKeyCompleteMotionGestureInputEventFactory import GameKeyCompleteMotionGestureInputEventFactory
        from ab.org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
        from ab.org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        super(GameKeyCompleteMotionGestureInputEvent, self).__init__(name, motionGestureInput)
        GameKeyCompleteMotionGestureInputEvent._init_fields(self)
        self.inputToGameKeyMapping = inputToGameKeyMapping
        GameKeyCompleteMotionGestureInputEventFactory.getInstance().add(self)
        self.update()
    

    def getSourceId(self):
        return self.SOURCE_ID
    

    def update(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.setGameKey(self.inputToGameKeyMapping.getInstance(self.getMotionGestureInput().getId()))
            self.setGameKeyEvent(self.gameKeyEventFactory.getInstanceForInput(self, self.getGameKey()))
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.UPDATE, e)
    

    @java_hints(gameKeyEvent="GameKeyEvent")
    def setGameKeyEvent(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        self.gameKeyEvent = gameKeyEvent
    

    def getGameKeyEvent(self):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        return self.gameKeyEvent
    

    @java_hints(gameKey="GameKey")
    def setGameKey(self, gameKey):
        from ab.org.allbinary.game.input.GameKey import GameKey
        self.gameKey = gameKey
    

    def getGameKey(self):
        from ab.org.allbinary.game.input.GameKey import GameKey
        return self.gameKey
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
# from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
# from org.allbinary.string.CommonStrings import CommonStrings


