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
# package org.allbinary.game.layer.pickup

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.pickup.PickupBehaviorInterface import PickupBehaviorInterface


class PickupBehavior(PickupBehaviorInterface):
    NULL_PICKUP_BEHAVIOR = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "countedIndex" not in vars(self): self.countedIndex = 0
        if "ownerLayerInterface" not in vars(self): self.ownerLayerInterface = None
    

    @staticmethod
    def getNullInstance():
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if PickupBehavior.NULL_PICKUP_BEHAVIOR == NullUtil.getInstance().NULL_OBJECT:
            PickupBehavior.NULL_PICKUP_BEHAVIOR = PickupBehavior(CollidableCompositeLayer.getNullInstance(), 0)
        return PickupBehavior.NULL_PICKUP_BEHAVIOR
    

    def __init__(self, ownerLayerInterface, countedIndex):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        PickupBehavior._init_fields(self)
        self.ownerLayerInterface = ownerLayerInterface
        self.countedIndex = countedIndex
    

    def doPickup(self, pickupProcessorInterface):
        from ab.org.allbinary.game.health.HealthInterfaceCompositeInterface import HealthInterfaceCompositeInterface
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            healthInterfaceCompositeInterface = self.ownerLayerInterface
            if java_predicate(healthInterfaceCompositeInterface.getHealthInterface(), "isAlive"):
                pickupProcessorInterface.process(self.ownerLayerInterface)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "doPickup", e)
    

    def doPickupLayer(self, pickupLayerInterface):
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerTypeFactory import PickedUpLayerTypeFactory
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            pickedUpLayerInterfaceFactoryInterface = pickupLayerInterface.getPickedUpLayerInterfaceFactoryInterface()
            pickedUpLayerType = pickedUpLayerInterfaceFactoryInterface.getPickedUpLayerType()
            pickedUpLayerTypeFactory = PickedUpLayerTypeFactory.getInstance()
            if pickedUpLayerType == pickedUpLayerTypeFactory.BEAM or pickedUpLayerType == pickedUpLayerTypeFactory.MINE or pickedUpLayerType == pickedUpLayerTypeFactory.PROJECTILE or pickedUpLayerType == pickedUpLayerTypeFactory.ENHANCEMENT:
                self.add(pickedUpLayerInterfaceFactoryInterface)
            elif pickedUpLayerInterfaceFactoryInterface.getPickedUpLayerType() == pickedUpLayerTypeFactory.PART:
                collidableDestroyableDamageableLayer = self.ownerLayerInterface
                collidableDestroyableDamageableLayer.addPart(pickedUpLayerInterfaceFactoryInterface)
            elif pickedUpLayerType == pickedUpLayerTypeFactory.NONE:
                pass
            else:
                pickupProcessorInterface = pickedUpLayerInterfaceFactoryInterface
                self.doPickup(pickupProcessorInterface)
            pickupLayerInterface.setPickedUp()
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putOE(commonStrings.EXCEPTION, self, "doPickup", e)
    

    def add(self, countedPickedUpLayerInterfaceFactoryInterface):
        partIndex = countedPickedUpLayerInterfaceFactoryInterface.getId() + self.countedIndex
        self.addAt(countedPickedUpLayerInterfaceFactoryInterface, partIndex)
    

    def addAt(self, countedPickedUpLayerInterfaceFactoryInterface, partIndex):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.game.part.CountedLayerInterfaceFactoryPart import CountedLayerInterfaceFactoryPart
        collidableDestroyableDamageableLayer = self.ownerLayerInterface
        countedLayerInterfaceFactory = collidableDestroyableDamageableLayer.getPartInterfaceArray()[partIndex]
        countedLayerInterfaceFactory.setTotal(countedLayerInterfaceFactory.getTotal() + countedPickedUpLayerInterfaceFactoryInterface.getTotal())
    

    def getFirstAvailableCountedLayerInterfaceFactory(self, pickedUpLayerTypeArray):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.game.part.CountedLayerInterfaceFactoryPart import CountedLayerInterfaceFactoryPart
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        collidableDestroyableDamageableLayer = self.ownerLayerInterface
        partInterfaceArray = collidableDestroyableDamageableLayer.getPartInterfaceArray()
        size = len(partInterfaceArray)
        nextCountedLayerInterfaceFactory = None
        countedPickedUpLayerInterfaceFactory = None
        for index in range(self.countedIndex, size):
            nextCountedLayerInterfaceFactory = collidableDestroyableDamageableLayer.getPartInterfaceArray()[index]
            countedPickedUpLayerInterfaceFactory = nextCountedLayerInterfaceFactory.getCountedPickedUpLayerInterfaceFactory()
            index2 = len(pickedUpLayerTypeArray)
            while True:
                index2 = index2 - 1
                if not (index2 >= 0): break
                if countedPickedUpLayerInterfaceFactory.getPickedUpLayerType() == pickedUpLayerTypeArray[index2]:
                    if nextCountedLayerInterfaceFactory.getTotal() > 0:
                        return nextCountedLayerInterfaceFactory
        return CountedLayerInterfaceFactoryPart.NULL_COUNTED_LAYER_INTERFACE_FACTORY
    

    # throws Exception
    def getCountedLayerInterfaceFactoryForSlot(self, slotIndex):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.game.part.CountedLayerInterfaceFactoryPart import CountedLayerInterfaceFactoryPart
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        currentSlot = 0
        collidableDestroyableDamageableLayer = self.ownerLayerInterface
        partInterfaceArray = collidableDestroyableDamageableLayer.getPartInterfaceArray()
        size = len(partInterfaceArray)
        nextCountedLayerInterfaceFactory = None
        for index in range(self.countedIndex, size):
            nextCountedLayerInterfaceFactory = collidableDestroyableDamageableLayer.getPartInterfaceArray()[index]
            if nextCountedLayerInterfaceFactory.getTotal() > 0:
                if currentSlot == slotIndex:
                    return nextCountedLayerInterfaceFactory
                else:
                    currentSlot += 1
        return CountedLayerInterfaceFactoryPart.NULL_COUNTED_LAYER_INTERFACE_FACTORY
    

    def getCountedIndex(self):
        return self.countedIndex
# from org.allbinary.game.health.HealthInterfaceCompositeInterface import HealthInterfaceCompositeInterface
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.game.part.CountedLayerInterfaceFactoryPart import CountedLayerInterfaceFactoryPart
# from org.allbinary.game.part.PartInterface import PartInterface
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _PickupBehavior_NULL_PICKUP_BEHAVIOR():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(PickupBehavior, "NULL_PICKUP_BEHAVIOR", _PickupBehavior_NULL_PICKUP_BEHAVIOR)

