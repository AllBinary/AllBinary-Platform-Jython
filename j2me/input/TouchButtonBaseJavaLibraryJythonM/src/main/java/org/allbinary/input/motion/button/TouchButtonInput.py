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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface
from ab.org.allbinary.game.input.Input import Input


@java_inherited_overloads
class TouchButtonInput(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Input, GameKeyEventSourceInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("gameKeyEventFactory", None)
        vars(self).setdefault("TOUCH_BUTTON_SOURCE_ID", 0)
        vars(self).setdefault("gameKeyEvent", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.gameKeyEventFactory = GameKeyEventFactory.getInstance()
        self.TOUCH_BUTTON_SOURCE_ID = self.gameKeyEventFactory.TOUCH_BUTTON_SOURCE_ID
        self.gameKeyEvent = GameKeyEvent.NONE
    

    @java_hints(id="int", name="str")
    def __init__(self, id, name):
        TouchButtonInput._java_defaults(self)
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        super(TouchButtonInput, self).__init__(id, name)
        TouchButtonInput._init_fields(self)
        inputFactory = InputFactory.getInstance()
        inputFactory.add(self.getId(), self)
    

    @java_hints(inputToGameKeyMapping="InputToGameKeyMapping")
    def update(self, inputToGameKeyMapping):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            gameKey = inputToGameKeyMapping.getInstance(self.getId())
            self.gameKeyEvent = self.gameKeyEventFactory.getInstanceForInput(self, gameKey)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.UPDATE, e)
    

    def getSourceId(self):
        return self.TOUCH_BUTTON_SOURCE_ID
    

    def getGameKeyEvent(self):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        return self.gameKeyEvent
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


