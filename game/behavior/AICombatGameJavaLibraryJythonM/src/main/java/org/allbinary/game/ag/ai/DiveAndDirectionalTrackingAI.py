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
# package org.allbinary.game.ag.ai

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.ai.BasicAI import BasicAI
from ab.org.allbinary.game.combat.destroy.event.DestroyedEventListenerInterface import DestroyedEventListenerInterface
from ab.org.allbinary.game.tracking.TrackingEventListenerInterface import TrackingEventListenerInterface


@java_inherited_overloads
class DiveAndDirectionalTrackingAI(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicAI, TrackingEventListenerInterface, DestroyedEventListenerInterface))
    def _java_defaults(self):
        vars(self).setdefault("mathUtil", None)
        vars(self).setdefault("directionFactory", None)
        vars(self).setdefault("gameTickTimeDelayHelper", None)
        vars(self).setdefault("timeDelayHelper", None)
        vars(self).setdefault("list_", None)
        vars(self).setdefault("directionalInterface", None)
        vars(self).setdefault("velocityInterface", None)
        vars(self).setdefault("directionToKeyMap", None)
        vars(self).setdefault("initialDropped", False)
        vars(self).setdefault("diveP", False)
        vars(self).setdefault("directionOfTarget", None)
        vars(self).setdefault("MIN_DISTANCE", 0)
        vars(self).setdefault("lastTrackingLayerInterface", None)
        vars(self).setdefault("artificialIntelligenceInterface", None)
        vars(self).setdefault("aiVistor", None)
        vars(self).setdefault("lastDirection", None)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.mathUtil = MathUtil.getInstance()
        self.directionFactory = DirectionFactory.getInstance()
        self.gameTickTimeDelayHelper = GameTickTimeDelayHelperFactory.getInstance()
        self.timeDelayHelper = TimeDelayHelper(500)
        self.list_ = BasicArrayListD()
        if "directionalInterface" not in vars(self): self.directionalInterface = None
        if "velocityInterface" not in vars(self): self.velocityInterface = None
        self.directionToKeyMap = [Canvas.LEFT, Canvas.DOWN, Canvas.UP, Canvas.RIGHT]
        if "initialDropped" not in vars(self): self.initialDropped = False
        if "diveP" not in vars(self): self.diveP = False
        self.directionOfTarget = Direction.getInstance(0)
        self.MIN_DISTANCE = 40
        self.lastTrackingLayerInterface = AllBinaryLayer.NULL_ALLBINARY_LAYER
        if "artificialIntelligenceInterface" not in vars(self): self.artificialIntelligenceInterface = None
        if "aiVistor" not in vars(self): self.aiVistor = None
        self.lastDirection = DirectionFactory.getInstance().NO_DIRECTION
    

    def __init__(self, ownerLayerInterface, artificialIntelligenceInterface, gameInput, visitor):
        DiveAndDirectionalTrackingAI._java_defaults(self)
        from ab.org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        from ab.org.allbinary.direction.DirectionalCompositeInterface import DirectionalCompositeInterface
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEventHandler import DestroyedEventHandler
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.game.physics.velocity.VelocityInterfaceCompositeInterface import VelocityInterfaceCompositeInterface
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.logic.util.visitor.Visitor import Visitor
        super(DiveAndDirectionalTrackingAI, self).__init__(ownerLayerInterface, gameInput)
        DiveAndDirectionalTrackingAI._init_fields(self)
        self.aiVistor = visitor
        self.artificialIntelligenceInterface = artificialIntelligenceInterface
        directionalCompositeInterface = self.getOwnerLayerInterface()
        self.directionalInterface = directionalCompositeInterface.getDirectionalInterface()
        velocityInterfaceCompositeInterface = self.getOwnerLayerInterface()
        self.velocityInterface = velocityInterfaceCompositeInterface.getVelocityProperties()
        DestroyedEventHandler.getInstance().addListenerInterface(self)
        self.init()
    

    # throws Exception
    def processAI(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        if java_predicate(self, "isBeyondTarget"):
            self.init()
            self.velocityInterface.zero()
        if not (self.diveP):
            self.target(allBinaryLayerManager)
        else:
            self.dive()
            self.attack()
        self.list_.clear()
    

    def init(self):
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        self.diveP = False
        self.directionOfTarget = DirectionFactory.getInstance().NOT_BORDERED_WITH
        TrackingEventHandler.getInstance().addListenerInterface(self)
    

    # throws Exception
    def target(self, allBinaryLayerManager):
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        if self.list_.size() == 0:
            return
        lastTrackingEvent = self.list_.removeAt(0)
        self.lastTrackingLayerInterface = lastTrackingEvent.getLayerInterface()
        layerInterface = self.lastTrackingLayerInterface
        ownerLayerInterface = self.getOwnerLayerInterface()
        groupArray = layerInterface.getGroupInterface()
        ownerGroupArray = ownerLayerInterface.getGroupInterface()
        if groupArray == ownerGroupArray:
            return
        x = self.lastTrackingLayerInterface.getXP()
        y = self.lastTrackingLayerInterface.getYP()
        yDistance = ownerLayerInterface.getYP() - y - ownerLayerInterface.getHeight()
        xDistance = ownerLayerInterface.getXP() - x - ownerLayerInterface.getWidth()
        directionFactory = DirectionFactory.getInstance()
        if self.mathUtil.abs(yDistance) > self.mathUtil.abs(xDistance):
            if yDistance > self.MIN_DISTANCE:
                self.directionOfTarget = directionFactory.UP
            elif yDistance < -self.MIN_DISTANCE:
                self.directionOfTarget = directionFactory.DOWN
        else:
            if xDistance > self.MIN_DISTANCE:
                self.directionOfTarget = directionFactory.LEFT
            elif xDistance < -self.MIN_DISTANCE:
                self.directionOfTarget = directionFactory.RIGHT
        if not (self.initialDropped) and self.directionOfTarget != directionFactory.NOT_BORDERED_WITH:
            self.drop()
        if self.initialDropped:
            if self.directionOfTarget == directionFactory.UP or self.directionOfTarget == directionFactory.DOWN:
                self.verticalTargeting(x)
            elif self.directionOfTarget == directionFactory.LEFT or self.directionOfTarget == directionFactory.RIGHT:
                self.horizontalTargeting(y)
            else:
                self.artificialIntelligenceInterface.processAI(allBinaryLayerManager)
    

    # throws Exception
    def verticalTargeting(self, x):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        ownerLayerInterface = self.getOwnerLayerInterface()
        if ownerLayerInterface.getXP() < x:
            self.moveRight()
        if ownerLayerInterface.getXP() > x:
            self.moveLeft()
        if ownerLayerInterface.getXP() > x - 3 and ownerLayerInterface.getXP() < x + 3:
            self.setDive()
    

    # throws Exception
    def horizontalTargeting(self, y):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        ownerLayerInterface = self.getOwnerLayerInterface()
        if ownerLayerInterface.getYP() < y:
            self.moveDown()
        if ownerLayerInterface.getYP() > y:
            self.moveUp()
        if ownerLayerInterface.getYP() > y - 3 and ownerLayerInterface.getYP() < y + 3:
            self.setDive()
    

    def setDive(self):
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        self.diveP = True
        self.velocityInterface.zero()
        TrackingEventHandler.getInstance().removeListener(self)
    

    # throws Exception
    def moveRight(self):
        self.setLastDirection(self.directionFactory.RIGHT)
        self.directionalInterface.setFrameByDirection(self.lastDirection)
        self.aiVistor.visit(self)
    

    # throws Exception
    def moveLeft(self):
        self.setLastDirection(self.directionFactory.LEFT)
        self.directionalInterface.setFrameByDirection(self.lastDirection)
        self.aiVistor.visit(self)
    

    # throws Exception
    def moveDown(self):
        self.setLastDirection(self.directionFactory.DOWN)
        self.directionalInterface.setFrameByDirection(self.lastDirection)
        self.aiVistor.visit(self)
    

    # throws Exception
    def moveUp(self):
        self.setLastDirection(self.directionFactory.UP)
        self.directionalInterface.setFrameByDirection(self.lastDirection)
        self.aiVistor.visit(self)
    

    # throws Exception
    def dive(self):
        self.directionalInterface.setFrameByDirection(self.directionOfTarget)
        self.aiVistor.visit(self)
    

    # throws Exception
    def attack(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        java_super_call(super(DiveAndDirectionalTrackingAI, self), "processKeyAI", Canvas.KEY_NUM1)
    

    # throws Exception
    def drop(self):
        if self.timeDelayHelper.isTime(self.gameTickTimeDelayHelper.startTime):
            self.initialDropped = True
            self.aiVistor.visit(self)
    

    def isBeyondTarget(self):
        if self.directionOfTarget == self.directionFactory.DOWN:
            if self.getOwnerLayerInterface().getYP() > self.lastTrackingLayerInterface.getYP() + self.MIN_DISTANCE:
                return True
            else:
                return False
        elif self.directionOfTarget == self.directionFactory.UP:
            if self.getOwnerLayerInterface().getYP() < self.lastTrackingLayerInterface.getYP() + self.MIN_DISTANCE:
                return True
            else:
                return False
        elif self.directionOfTarget == self.directionFactory.RIGHT:
            if self.getOwnerLayerInterface().getXP() > self.lastTrackingLayerInterface.getXP() + self.MIN_DISTANCE:
                return True
            else:
                return False
        elif self.directionOfTarget == self.directionFactory.LEFT:
            if self.getOwnerLayerInterface().getXP() < self.lastTrackingLayerInterface.getXP() + self.MIN_DISTANCE:
                return True
            else:
                return False
        else:
            return False
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    def onMovement(self, trackingEvent):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        self.list_.add(trackingEvent)
    

    def onDestroyed(self, destroyedEvent):
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEvent import DestroyedEvent
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEventHandler import DestroyedEventHandler
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        if self.getOwnerLayerInterface() == destroyedEvent.getLayerInterface():
            TrackingEventHandler.getInstance().removeListener(self)
            DestroyedEventHandler.getInstance().removeListener(self)
    

    def setLastDirection(self, lastDirection):
        from ab.org.allbinary.direction.Direction import Direction
        self.lastDirection = lastDirection
        value = self.getLastDirection().getValue()
        if value < 4:
            java_super_call(super(DiveAndDirectionalTrackingAI, self), "setLastKey", self.directionToKeyMap[value])
    

    def setLastKey(self, lastKey):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        java_super_call(super(DiveAndDirectionalTrackingAI, self), "setLastKey", lastKey)
        if self.getLastKey() == Canvas.LEFT:
            self.lastDirection = DirectionFactory.getInstance().LEFT
        elif self.getLastKey() == Canvas.DOWN:
            self.lastDirection = DirectionFactory.getInstance().DOWN
        elif self.getLastKey() == Canvas.UP:
            self.lastDirection = DirectionFactory.getInstance().UP
        elif self.getLastKey() == Canvas.RIGHT:
            self.lastDirection = DirectionFactory.getInstance().RIGHT
    

    def getLastDirection(self):
        from ab.org.allbinary.direction.Direction import Direction
        return self.lastDirection
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringBuffer.append(java_super_call(super(DiveAndDirectionalTrackingAI, self), "toString"))
        stringBuffer.append(" LastDirection: ")
        stringBuffer.append(StringUtil.getInstance().toString(self.getLastDirection()))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.direction.DirectionFactory import DirectionFactory
# from org.allbinary.direction.DirectionalCompositeInterface import DirectionalCompositeInterface
# from org.allbinary.direction.DirectionalInterface import DirectionalInterface
# from org.allbinary.game.combat.destroy.event.DestroyedEvent import DestroyedEvent
# from org.allbinary.game.combat.destroy.event.DestroyedEventHandler import DestroyedEventHandler
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
# from org.allbinary.game.physics.velocity.VelocityInterfaceCompositeInterface import VelocityInterfaceCompositeInterface
# from org.allbinary.game.tracking.TrackingEvent import TrackingEvent
# from org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.math.MathUtil import MathUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.logic.util.visitor.Visitor import Visitor
# from org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


