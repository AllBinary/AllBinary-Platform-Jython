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
from ab.org.allbinary.game.input.CompleteMotionGestureInputEventListener import CompleteMotionGestureInputEventListener


@java_inherited_overloads
class GameKeyFromMotionGestureEventListener(CompleteMotionGestureInputEventListener):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("previousGameKeyEvent", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.previousGameKeyEvent = GameKeyEvent.NONE

    def __init__(self):
        GameKeyFromMotionGestureEventListener._java_defaults(self)
        super(GameKeyFromMotionGestureEventListener, self).__init__()
        GameKeyFromMotionGestureEventListener._init_fields(self)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    @java_hints(completeMotionGestureInputEvent="CompleteMotionGestureInputEvent")
    def onCompleteMotionGestureInputEvent(self, completeMotionGestureInputEvent):
        from ab.org.allbinary.game.input.CompleteMotionGestureInputEvent import CompleteMotionGestureInputEvent
        from ab.org.allbinary.game.input.event.DownGameKeyEventHandler import DownGameKeyEventHandler
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            gameKeyCompleteMotionGestureInputEvent = completeMotionGestureInputEvent
            gameKeyEvent = gameKeyCompleteMotionGestureInputEvent.getGameKeyEvent()
            if gameKeyEvent is not self.previousGameKeyEvent:
                if self.previousGameKeyEvent is not GameKeyEvent.NONE:
                    UpGameKeyEventHandler.getInstance().fireEvent(self.previousGameKeyEvent)
                self.previousGameKeyEvent = gameKeyEvent
                if gameKeyEvent is not None and gameKeyEvent is not GameKeyEvent.NONE:
                    DownGameKeyEventHandler.getInstance().fireEvent(gameKeyEvent)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "onCompleteMotionGestureInputEvent", e)
# from org.allbinary.game.input.CompleteMotionGestureInputEvent import CompleteMotionGestureInputEvent
# from org.allbinary.game.input.event.DownGameKeyEventHandler import DownGameKeyEventHandler
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.string.CommonStrings import CommonStrings


