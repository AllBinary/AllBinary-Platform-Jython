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
    

    def __init__(self, gameKeyEventList, removalGameKeyEventList):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        GameInput._init_fields(self)
        self.gameKeyEventList = gameKeyEventList
        self.removalGameKeyEventList = removalGameKeyEventList
        self.isRemoveDuplicateKeyPresses = Features.getInstance().isFeature(InputFeatureFactory.getInstance().REMOVE_DUPLICATE_KEY_PRESSES)
    

    def add(self, gameKeyEvent):
        with self._lock:
            return GameInput.__dict__["_add_unlocked"].__get__(self, GameInput)(gameKeyEvent)

    def _add_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        if self.isRemoveDuplicateKeyPresses and self.gameKeyEventList.contains(gameKeyEvent):
            return
        if gameKeyEvent is not None:
            self.gameKeyEventList.add(gameKeyEvent)
        else:
            self.logUtil.putF("Danger Passed Null GameKeyEvent", self, self.commonStrings.ADD)
    

    def addForRemoval(self, gameKeyEvent):
        with self._lock:
            return GameInput.__dict__["_addForRemoval_unlocked"].__get__(self, GameInput)(gameKeyEvent)

    def _addForRemoval_unlocked(self, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        self.removalGameKeyEventList.add(gameKeyEvent)
    

    def isForRemoval(self, gameKeyEvent):
        with self._lock:
            return GameInput.__dict__["_isForRemoval_unlocked"].__get__(self, GameInput)(gameKeyEvent)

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
        while True:
            index = index - 1
            if not (index >= 0): break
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
            while True:
                index2 = index2 - 1
                if not (index2 >= 0): break
                if list_.objectArray[index2] == anyType:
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


