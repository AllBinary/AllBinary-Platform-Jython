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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading


class GameInput(object):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "gameKeyEventList" not in vars(self): self.gameKeyEventList = None
        if "removalGameKeyEventList" not in vars(self): self.removalGameKeyEventList = None
        if "isRemoveDuplicateKeyPresses" not in vars(self): self.isRemoveDuplicateKeyPresses = False
    

    @java_hints(gameKeyEventList="BasicArrayList", removalGameKeyEventList="BasicArrayList")
    def __init__(self, gameKeyEventList, removalGameKeyEventList):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        GameInput._init_fields(self)
        self.gameKeyEventList = gameKeyEventList
        self.removalGameKeyEventList = removalGameKeyEventList
        self.isRemoveDuplicateKeyPresses = Features.getInstance().isFeature(InputFeatureFactory.getInstance().REMOVE_DUPLICATE_KEY_PRESSES)
    

    @java_hints(gameKeyEvent="GameKeyEvent")
    def add(self, gameKeyEvent):
        with self._lock:
            return GameInput.__dict__["_add_unlocked"].__get__(self, GameInput)(gameKeyEvent)

    @java_hints(gameKeyEvent="GameKeyEvent")
    def _add_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        if self.isRemoveDuplicateKeyPresses and self.gameKeyEventList.contains(gameKeyEvent):
            return
        if gameKeyEvent is not None:
            self.gameKeyEventList.add(gameKeyEvent)
        else:
            self.logUtil.putF("Danger Passed Null GameKeyEvent", self, self.commonStrings.ADD)
    

    @java_hints(gameKeyEvent="GameKeyEvent")
    def addForRemoval(self, gameKeyEvent):
        with self._lock:
            return GameInput.__dict__["_addForRemoval_unlocked"].__get__(self, GameInput)(gameKeyEvent)

    @java_hints(gameKeyEvent="GameKeyEvent")
    def _addForRemoval_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        self.removalGameKeyEventList.add(gameKeyEvent)
    

    @java_hints(gameKeyEvent="GameKeyEvent")
    def isForRemoval(self, gameKeyEvent):
        with self._lock:
            return GameInput.__dict__["_isForRemoval_unlocked"].__get__(self, GameInput)(gameKeyEvent)

    @java_hints(gameKeyEvent="GameKeyEvent")
    def _isForRemoval_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        return self.removalGameKeyEventList.contains(gameKeyEvent)
    

    def clear(self):
        with self._lock:
            return GameInput.__dict__["_clear_unlocked"].__get__(self, GameInput)()

    def _clear_unlocked(self):
        self.gameKeyEventList.clear()
    

    def removeNonAIInputGameKeyEvents(self):
        with self._lock:
            return GameInput.__dict__["_removeNonAIInputGameKeyEvents_unlocked"].__get__(self, GameInput)()

    def _removeNonAIInputGameKeyEvents_unlocked(self):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = self.gameKeyEventList
        gameKeyEvent = None
        index = list_.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            gameKeyEvent = list_.objectArray[index]
            if gameKeyEvent.getSourceId() != 1:
                list_.removeAt(index)
    

    def update(self):
        with self._lock:
            return GameInput.__dict__["_update_unlocked"].__get__(self, GameInput)()

    def _update_unlocked(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        removeList = self.removalGameKeyEventList
        list_ = self.gameKeyEventList
        size = removeList.size()
        for index in range(0, size):
            anyType = removeList.objectArray[index]
            index2 = list_.size()
            while [index2 for index2 in (index2 - 1 if index2 > -1073741823 else (index2 - 1 if index2 != -2147483648 else 2147483647),)][0] >= 0:
                if list_.objectArray[index2] is anyType:
                    list_.removeAt(index2)
        removeList.clear()
    

    def getRemovalGameKeyEventList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.removalGameKeyEventList
    

    def getGameKeyEventList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.gameKeyEventList
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList


