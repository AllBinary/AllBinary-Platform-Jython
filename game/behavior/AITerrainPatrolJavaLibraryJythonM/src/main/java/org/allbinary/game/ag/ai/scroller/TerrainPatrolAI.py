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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.ag.ai.scroller.PacePatrolAI import PacePatrolAI


@java_inherited_overloads
class TerrainPatrolAI(PacePatrolAI):
    def _java_defaults(self):
        vars(self).setdefault("terrainEventListener", None)
        vars(self).setdefault("DOWN", None)
        vars(self).setdefault("CLIFF", None)

    def _init_fields(self):
        from ab.org.allbinary.game.terrain.BasicTerrainInfo import BasicTerrainInfo
        from ab.org.allbinary.game.terrain.TerrainEventListener import TerrainEventListener
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        self.terrainEventListener = TerrainEventListener()
        self.DOWN = AngleFactory.getInstance().DOWN
        self.CLIFF = BasicTerrainInfo(self.DOWN)
    

    @java_hints(hashtable="ABHashtable[object, object]", ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, hashtable, ownerLayerInterface, gameInput):
        TerrainPatrolAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.game.terrain.TerrainEventCircularStaticPool import TerrainEventCircularStaticPool
        from ab.org.allbinary.game.terrain.TerrainEventHandler import TerrainEventHandler
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        super(TerrainPatrolAI, self).__init__(hashtable, ownerLayerInterface, gameInput)
        TerrainPatrolAI._init_fields(self)
        TerrainEventHandler.getInstance(ownerLayerInterface).addListener(self.terrainEventListener)
        self.terrainEventListener.onTerrainEvent(TerrainEventCircularStaticPool.getInstance().getNext(self.CLIFF))
    

    def update(self):
        java_super_call(super(TerrainPatrolAI, self), "update")
        self.changeDirectionIfCliffReached()
    

    def changeDirectionIfCliffReached(self):
        from ab.org.allbinary.game.terrain.BasicTerrainInfo import BasicTerrainInfo
        from ab.org.allbinary.game.terrain.TerrainEvent import TerrainEvent
        from ab.org.allbinary.math.Angle import Angle
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = self.terrainEventListener.getList()
        size = list_.size()
        for index in range(0, size):
            terrainEvent = list_.removeAt(index)
            basicTerrainInfo = terrainEvent.getBasicTerrainInfo()
            angle = basicTerrainInfo.getAngle()
            if angle is self.DOWN:
                self.nextDirection()
                if not (self.isFollowLimitedByTerrain):
                    self.logUtil.putF("Following Limited", self, "onTerrainEvent")
                    self.isFollowLimitedByTerrain = True
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.game.terrain.BasicTerrainInfo import BasicTerrainInfo
# from org.allbinary.game.terrain.TerrainEvent import TerrainEvent
# from org.allbinary.game.terrain.TerrainEventCircularStaticPool import TerrainEventCircularStaticPool
# from org.allbinary.game.terrain.TerrainEventHandler import TerrainEventHandler
# from org.allbinary.game.terrain.TerrainEventListener import TerrainEventListener
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.math.Angle import Angle
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList


