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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.ai.BasicAI import BasicAI


@java_inherited_overloads
class FlockingAI(BasicAI):
    def _java_defaults(self):
        vars(self).setdefault("allowedDistance", 0)

    def _init_fields(self):
        if "allowedDistance" not in vars(self): self.allowedDistance = 0
    

    def __init__(self, hashtable, ownerLayerInterface, gameInput):
        FlockingAI._java_defaults(self)
        from ab.org.allbinary.game.ag.ai.scroller.BasePatrolAI import BasePatrolAI
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        super(FlockingAI, self).__init__(ownerLayerInterface, gameInput)
        FlockingAI._init_fields(self)
        allowedDistance = hashtable.get(BasePatrolAI.MAX_DISTANCE)
        self.allowedDistance = int(allowedDistance)
    

    # throws Exception
    def processAI(self, allBinaryLayerManager):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
        from ab.org.allbinary.game.layer.identification.GroupLayerManagerListener import GroupLayerManagerListener
        from ab.org.allbinary.game.layer.weapon.WeaponLayer import WeaponLayer
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        maxDistance = 0
        farAllbinaryLayer = AllBinaryLayer.NULL_ALLBINARY_LAYER
        groupLayerManagerListener = GroupLayerManagerListener.getInstance()
        list_ = groupLayerManagerListener.getList(BasicGroupFactory.getInstance().ENEMY)
        size = list_.size()
        allBinaryLayer = None
        ownerLayerInterface = None
        for index in range(0, size):
            allBinaryLayer = list_.get(index)
            if allBinaryLayer.getType() != WeaponLayer.getStaticType():
                distance = self.getXYDistance(allBinaryLayer)
                if distance > maxDistance:
                    maxDistance = distance
                    farAllbinaryLayer = allBinaryLayer
                    if distance > self.allowedDistance:
                        break
        if maxDistance > self.allowedDistance:
            if farAllbinaryLayer != AllBinaryLayer.NULL_ALLBINARY_LAYER:
                ownerLayerInterface = self.getOwnerLayerInterface()
                if farAllbinaryLayer.getXP() < ownerLayerInterface.getXP():
                    self.processKeyAI(Canvas.LEFT)
                elif farAllbinaryLayer.getXP() > ownerLayerInterface.getXP():
                    self.processKeyAI(Canvas.RIGHT)
                elif farAllbinaryLayer.getYP() > ownerLayerInterface.getYP():
                    self.processKeyAI(Canvas.UP)
                elif farAllbinaryLayer.getYP() < ownerLayerInterface.getYP():
                    self.processKeyAI(Canvas.DOWN)
    

    def getXYDistance(self, allBinaryLayer):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        ownerLayerInterface = self.getOwnerLayerInterface()
        xTotalDistance = (allBinaryLayer.getXP() + allBinaryLayer.getHalfWidth()) - (ownerLayerInterface.getXP() + ownerLayerInterface.getHalfWidth())
        yTotalDistance = (allBinaryLayer.getYP() + allBinaryLayer.getHalfHeight()) - (ownerLayerInterface.getYP() + ownerLayerInterface.getHalfHeight())
        mathUtil = MathUtil.getInstance()
        totalDistance = mathUtil.abs(xTotalDistance) + mathUtil.abs(yTotalDistance)
        return totalDistance
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.game.layer.identification.GroupLayerManagerListener import GroupLayerManagerListener
# from org.allbinary.game.layer.weapon.WeaponLayer import WeaponLayer
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.math.MathUtil import MathUtil
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList


