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

import math
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.tracking.TrackingEventListenerInterface import TrackingEventListenerInterface
from ab.org.allbinary.game.ag.ai.scroller.BasePatrolAI import BasePatrolAI


@java_inherited_overloads
class PacePatrolAI(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasePatrolAI, TrackingEventListenerInterface))
    def _java_defaults(self):
        vars(self).setdefault("trackingList", None)
        vars(self).setdefault("firingDistance", 0)
        vars(self).setdefault("isFollowLimitedByTerrain", False)

    def _init_fields(self):
        if "trackingList" not in vars(self): self.trackingList = None
        if "firingDistance" not in vars(self): self.firingDistance = 0
        self.isFollowLimitedByTerrain = False
    

    @java_hints(hashtable="ABHashtable[object, object]", ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, hashtable, ownerLayerInterface, gameInput):
        PacePatrolAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(PacePatrolAI, self).__init__(hashtable, ownerLayerInterface, gameInput)
        PacePatrolAI._init_fields(self)
        TrackingEventHandler.getInstance().addListenerInterface(self)
        self.trackingList = BasicArrayListD()
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processAI(self, allBinaryLayerManager):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        self.update()
        direction = self.setFiringDirectionForTargetIfInRange()
        directionFactory = DirectionFactory.getInstance()
        if direction is directionFactory.LEFT:
            if self.lastKeyDirection != self.keyDirection or not (self.isFollowLimitedByTerrain):
                java_super_call(super(PacePatrolAI, self), "processKeyAI", Canvas.LEFT)
            self.keyDirection = Canvas.LEFT
            self.lastKeyDirection = self.keyDirection
            self.xTotalDistance = 0
            java_super_call(super(PacePatrolAI, self), "processKeyAI", Canvas.KEY_NUM1)
        elif direction is directionFactory.RIGHT:
            if self.lastKeyDirection != self.keyDirection or not (self.isFollowLimitedByTerrain):
                java_super_call(super(PacePatrolAI, self), "processKeyAI", Canvas.RIGHT)
            self.keyDirection = Canvas.RIGHT
            self.lastKeyDirection = self.keyDirection
            self.xTotalDistance = 0
            java_super_call(super(PacePatrolAI, self), "processKeyAI", Canvas.KEY_NUM1)
        else:
            java_super_call(super(PacePatrolAI, self), "processKeyAI", self.keyDirection)
    

    def setFiringDirectionForTargetIfInRange(self):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionCompositeInterface import DirectionCompositeInterface
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.LayerInterface import LayerInterface
        directionFactory = DirectionFactory.getInstance()
        ownerLayerInterface = self.getOwnerLayerInterface()
        direction = directionFactory.NOT_BORDERED_WITH
        lastTrackingEvent = None
        lastTrackingLayerInterface = None
        directionCompositeInterface = None
        size = self.trackingList.size()
        for index in range(0, size):
            lastTrackingEvent = self.trackingList.get(0)
            lastTrackingLayerInterface = lastTrackingEvent.getLayerInterface()
            x = lastTrackingLayerInterface.getXP()
            y = lastTrackingLayerInterface.getYP()
            yDistance = ownerLayerInterface.getYP() - y - ownerLayerInterface.getHeight()
            xDistance = ownerLayerInterface.getXP() - x - ownerLayerInterface.getWidth()
            absXDistance = (xDistance if xDistance == -2147483648 else abs(xDistance))
            absYDistance = (yDistance if yDistance == -2147483648 else abs(yDistance))
            if absYDistance <= 100:
                if absXDistance < java_idiv(self.getFiringDistance(), 2):
                    directionCompositeInterface = self.getOwnerLayerInterface()
                    if xDistance < 0 and directionCompositeInterface.getDirection() is directionFactory.RIGHT:
                        direction = directionFactory.RIGHT
                    elif xDistance > 0 and directionCompositeInterface.getDirection() is directionFactory.LEFT:
                        direction = directionFactory.LEFT
        return direction
    

    def disable(self):
        pass
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    @java_hints(trackingEvent="TrackingEvent")
    def onMovement(self, trackingEvent):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        self.trackingList.clear()
        self.trackingList.add(trackingEvent)
    

    def getFiringDistance(self):
        return self.firingDistance
    

    @java_hints(firingDistance="int")
    def setFiringDistance(self, firingDistance):
        self.firingDistance = firingDistance
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.direction.DirectionCompositeInterface import DirectionCompositeInterface
# from org.allbinary.direction.DirectionFactory import DirectionFactory
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.game.tracking.TrackingEvent import TrackingEvent
# from org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.layer.LayerInterface import LayerInterface
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


