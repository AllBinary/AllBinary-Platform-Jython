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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.ai.BasicAI import BasicAI


@java_inherited_overloads
class BasePatrolAI(BasicAI):
    MAX_DISTANCE = None
    DIRECTION_ARRAY = None
    FIRING_DISTANCE = None
    SPEED = None
    def _java_defaults(self):
        vars(self).setdefault("maxDistance", None)
        vars(self).setdefault("currentDistance", 0)
        vars(self).setdefault("xTotalDistance", 0)
        vars(self).setdefault("lastKeyDirection", 0)
        vars(self).setdefault("keyDirection", 0)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        if "maxDistance" not in vars(self): self.maxDistance = None
        if "currentDistance" not in vars(self): self.currentDistance = 0
        if "xTotalDistance" not in vars(self): self.xTotalDistance = 0
        self.lastKeyDirection = Canvas.RIGHT
        self.keyDirection = Canvas.RIGHT
    

    @java_hints(hashtable="ABHashtable[object, object]", ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, hashtable, ownerLayerInterface, gameInput):
        BasePatrolAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        super(BasePatrolAI, self).__init__(ownerLayerInterface, gameInput)
        BasePatrolAI._init_fields(self)
        self.maxDistance = hashtable.get(BasePatrolAI.MAX_DISTANCE)
        self.currentDistance = int(self.maxDistance)
    

    def update(self):
        self.updateTotalDistance()
        self.changeDirectionIfReachedPacingAreaMax()
    

    def updateTotalDistance(self):
        from ab.org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
        from ab.org.allbinary.game.physics.velocity.VelocityInterfaceCompositeInterface import VelocityInterfaceCompositeInterface
        velocityInterfaceCompositeInterface = self.getOwnerLayerInterface()
        velocityProperties = velocityInterfaceCompositeInterface.getVelocityProperties()
        self.xTotalDistance += velocityProperties.getVelocityXBasicDecimalP().getScaled()
    

    def changeDirectionIfReachedPacingAreaMax(self):
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        mathUtil = MathUtil.getInstance()
        totalDistance = mathUtil.abs(self.xTotalDistance)
        if totalDistance > self.currentDistance:
            self.nextDirection()
    

    def nextDirection(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        if self.lastKeyDirection == Canvas.LEFT:
            self.keyDirection = Canvas.RIGHT
            self.lastKeyDirection = self.keyDirection
            self.xTotalDistance = 0
        elif self.lastKeyDirection == Canvas.RIGHT:
            self.keyDirection = Canvas.LEFT
            self.lastKeyDirection = self.keyDirection
            self.xTotalDistance = 0
    

    def disable(self):
        pass
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
# from org.allbinary.game.physics.velocity.VelocityInterfaceCompositeInterface import VelocityInterfaceCompositeInterface
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.math.MathUtil import MathUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.util.ABHashtable import ABHashtable


def _BasePatrolAI_MAX_DISTANCE():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(2)

lazy_static(BasePatrolAI, "MAX_DISTANCE", _BasePatrolAI_MAX_DISTANCE)

def _BasePatrolAI_DIRECTION_ARRAY():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(3)

lazy_static(BasePatrolAI, "DIRECTION_ARRAY", _BasePatrolAI_DIRECTION_ARRAY)

def _BasePatrolAI_FIRING_DISTANCE():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(4)

lazy_static(BasePatrolAI, "FIRING_DISTANCE", _BasePatrolAI_FIRING_DISTANCE)

def _BasePatrolAI_SPEED():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(5)

lazy_static(BasePatrolAI, "SPEED", _BasePatrolAI_SPEED)

