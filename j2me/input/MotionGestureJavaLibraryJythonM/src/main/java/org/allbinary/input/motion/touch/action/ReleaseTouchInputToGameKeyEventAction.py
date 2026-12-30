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
# package org.allbinary.input.motion.touch.action

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.motion.action.GameKeyCompleteMotionGestureInputEvent import GameKeyCompleteMotionGestureInputEvent


@java_inherited_overloads
class ReleaseTouchInputToGameKeyEventAction(GameKeyCompleteMotionGestureInputEvent):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("NONE", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        self.NONE = GameKeyFactory.getInstance().NONE
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if ReleaseTouchInputToGameKeyEventAction.instance is NullUtil.getInstance().NULL_OBJECT:
            ReleaseTouchInputToGameKeyEventAction.instance = ReleaseTouchInputToGameKeyEventAction()
        return ReleaseTouchInputToGameKeyEventAction.instance
    

    def __init__(self):
        ReleaseTouchInputToGameKeyEventAction._java_defaults(self)
        from ab.org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        super(ReleaseTouchInputToGameKeyEventAction, self).__init__("Release Action", TouchMotionGestureFactory.getInstance().RELEASED, PlatformInputMappingFactory.getInstance().getPersistentInputMappingInstance().getInputMapping())
        ReleaseTouchInputToGameKeyEventAction._init_fields(self)
        try:
            self.setGameKey(self.NONE)
            self.setGameKeyEvent(GameKeyEventFactory.getInstance().getInstanceForInput(self, self.NONE))
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.CONSTRUCTOR, e)
    

    def update(self):
        pass
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.GameKeyFactory import GameKeyFactory
# from org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _ReleaseTouchInputToGameKeyEventAction_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(ReleaseTouchInputToGameKeyEventAction, "instance", _ReleaseTouchInputToGameKeyEventAction_instance)

