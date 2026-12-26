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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    

    @java_hints(gameKeyEvent="GameKeyEvent")
    def onDownGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return NoPlayerGameInput.__dict__["_onDownGameKeyEvent_unlocked"].__get__(self, NoPlayerGameInput)(gameKeyEvent)

    @java_hints(gameKeyEvent="GameKeyEvent")
    def _onDownGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        pass
    

    @java_hints(gameKeyEvent="GameKeyEvent")
    def onUpGameKeyEvent(self, gameKeyEvent):
        with self._lock:
            return NoPlayerGameInput.__dict__["_onUpGameKeyEvent_unlocked"].__get__(self, NoPlayerGameInput)(gameKeyEvent)

    @java_hints(gameKeyEvent="GameKeyEvent")
    def _onUpGameKeyEvent_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        pass
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _NoPlayerGameInput_SINGLETON():
    return NoPlayerGameInput()

lazy_static(NoPlayerGameInput, "SINGLETON", _NoPlayerGameInput_SINGLETON)

