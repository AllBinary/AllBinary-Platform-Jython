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
# package org.allbinary.game.ag.ai.scroller

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.ai.BasicAI import BasicAI


@java_inherited_overloads
class HorizontalScreenPatrolAI(BasicAI):
    SOUND = None
    def _java_defaults(self):
        vars(self).setdefault("keyDirection", 0)
        vars(self).setdefault("displayInfoSingleton", None)
        vars(self).setdefault("firingX", 0)
        vars(self).setdefault("firedIndex", 0)
        vars(self).setdefault("MAX_FIRE", 0)
        vars(self).setdefault("timeDelayHelper", None)
        vars(self).setdefault("secondaryPlayerQueue", None)
        vars(self).setdefault("sound", None)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.keyDirection = Canvas.LEFT
        self.displayInfoSingleton = DisplayInfoSingleton.getInstance()
        self.firingX = self.displayInfoSingleton.getLastHalfWidth()
        self.firedIndex = 0
        self.MAX_FIRE = 28
        self.timeDelayHelper = TimeDelayHelper(240)
        self.secondaryPlayerQueue = SecondaryPlayerQueueFactory.getInstance()
        if "sound" not in vars(self): self.sound = None
    

    @java_hints(hashtable="ABHashtable[object, object]", ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, hashtable, ownerLayerInterface, gameInput):
        HorizontalScreenPatrolAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.audio.Sound import Sound
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        super(HorizontalScreenPatrolAI, self).__init__(ownerLayerInterface, gameInput)
        HorizontalScreenPatrolAI._init_fields(self)
        self.sound = hashtable.get(HorizontalScreenPatrolAI.SOUND)
        if self.sound is None:
            raise Exception("No Sound Provided!!")
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processAI(self, allBinaryLayerManager):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        java_super_call(super(HorizontalScreenPatrolAI, self), "processKeyAI", self.keyDirection)
        if java_predicate(self.timeDelayHelper, "isTimeTNT"):
            layerInterface = self.getOwnerLayerInterface()
            currentOwnerLayerX = layerInterface.getXP()
            if currentOwnerLayerX < -layerInterface.getWidth():
                y = MyRandomFactory.getInstance().getAbsoluteNextIntAllowZero(50)
                layerInterface.setPosition(self.displayInfoSingleton.getLastWidth() + layerInterface.getWidth() + 50, y, layerInterface.getZP())
                self.firedIndex = 0
                self.firingX = self.displayInfoSingleton.getLastHalfWidth() + MyRandomFactory.getInstance().getNextInt(self.displayInfoSingleton.getLastHalfWidth())
                self.secondaryPlayerQueue.add(self.sound)
            if currentOwnerLayerX < self.firingX and currentOwnerLayerX > -layerInterface.getWidth():
                java_super_call(super(HorizontalScreenPatrolAI, self), "processKeyAI", Canvas.KEY_NUM1)
                gameLayerManager = allBinaryLayerManager
                FIRE = (gameLayerManager.getGameInfo().getCurrentLevel() + 12) >> 2
                if FIRE > self.MAX_FIRE:
                    FIRE = self.MAX_FIRE
                if self.firedIndex > FIRE:
                    self.firedIndex = 0
                    self.firingX = -2147483648
                self.firedIndex = self.firedIndex + 1 if self.firedIndex != 2147483647 else -2147483648
    

    def nextDirection(self):
        pass
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.media.audio.PlayerQueue import PlayerQueue
# from org.allbinary.media.audio.SecondaryPlayerQueueFactory import SecondaryPlayerQueueFactory
# from org.allbinary.media.audio.Sound import Sound
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.ABHashtable import ABHashtable


def _HorizontalScreenPatrolAI_SOUND():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(433)

lazy_static(HorizontalScreenPatrolAI, "SOUND", _HorizontalScreenPatrolAI_SOUND)

