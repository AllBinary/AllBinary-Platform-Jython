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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput


@java_inherited_overloads
class NoPlayerGameInput(PlayerGameInput):
    SINGLETON = None
    _lock = threading.RLock()
    

    @staticmethod
    def getInstance():
        return NoPlayerGameInput.SINGLETON
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(NoPlayerGameInput, self).__init__(BasicArrayListD(), BasicArrayListD(), -1)
    

    def onDownGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return NoPlayerGameInput.__dict__["_onDownGameKeyEvent_unlocked"].__get__(self, NoPlayerGameInput)(gameKeyEvent)

    def _onDownGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        pass
    

    def onUpGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return NoPlayerGameInput.__dict__["_onUpGameKeyEvent_unlocked"].__get__(self, NoPlayerGameInput)(gameKeyEvent)

    def _onUpGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        pass
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _NoPlayerGameInput_SINGLETON():
    return NoPlayerGameInput()

lazy_static(NoPlayerGameInput, "SINGLETON", _NoPlayerGameInput_SINGLETON)

