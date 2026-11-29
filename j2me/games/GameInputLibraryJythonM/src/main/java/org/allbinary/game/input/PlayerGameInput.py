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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.input.event.GameKeyEventListenerInterface import GameKeyEventListenerInterface
from ab.org.allbinary.game.input.GameInput import GameInput


@java_inherited_overloads
class PlayerGameInput(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(GameInput, GameKeyEventListenerInterface))
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("gameInputStrings", None)
        vars(self).setdefault("playerInputId", 0)

    def _init_fields(self):
        self.gameInputStrings = GameInputStrings.getInstance()
        if "playerInputId" not in vars(self): self.playerInputId = 0
    

    def __init__(self, gameKeyEventList, removalGameKeyEventList, playerInputId):
        PlayerGameInput._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(PlayerGameInput, self).__init__(gameKeyEventList, removalGameKeyEventList)
        PlayerGameInput._init_fields(self)
        self.playerInputId = playerInputId
    

    def onPressGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return PlayerGameInput.__dict__["_onPressGameKeyEvent_unlocked"].__get__(self, PlayerGameInput)(gameKeyEvent)

    def _onPressGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        self.add(gameKeyEvent)
        self.addForRemoval(gameKeyEvent)
    

    def onDownGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return PlayerGameInput.__dict__["_onDownGameKeyEvent_unlocked"].__get__(self, PlayerGameInput)(gameKeyEvent)

    def _onDownGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        self.add(gameKeyEvent)
    

    def onDownKeyEvent(self, gameKeyEvent):
        with self._lock:
            return PlayerGameInput.__dict__["_onDownKeyEvent_unlocked"].__get__(self, PlayerGameInput)(gameKeyEvent)

    def _onDownKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        self.add(gameKeyEvent)
        self.addForRemoval(gameKeyEvent)
    

    def onDownKey(self, gameKeyEvent):
        with self._lock:
            return PlayerGameInput.__dict__["_onDownKey_unlocked"].__get__(self, PlayerGameInput)(gameKeyEvent)

    def _onDownKey_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        PreLogUtil.put(unicode(StringMaker().append(CommonLabels.getInstance().START_LABEL).append(unicode(gameKeyEvent))), self, self.gameInputStrings.ON_DOWN_GAME_KEY)
    

    def onUpGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return PlayerGameInput.__dict__["_onUpGameKeyEvent_unlocked"].__get__(self, PlayerGameInput)(gameKeyEvent)

    def _onUpGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        self.addForRemoval(gameKeyEvent)
    

    def onUpKeyEvent(self, gameKeyEvent):
        with self._lock:
            return PlayerGameInput.__dict__["_onUpKeyEvent_unlocked"].__get__(self, PlayerGameInput)(gameKeyEvent)

    def _onUpKeyEvent_unlocked(self, gameKeyEvent):
        pass
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    def getPlayerInputId(self):
        return self.playerInputId
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.util.BasicArrayList import BasicArrayList
from ab.org.allbinary.game.input.GameInputStrings import GameInputStrings


