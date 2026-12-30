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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
        if PickupBehavior.NULL_PICKUP_BEHAVIOR is NullUtil.getInstance().NULL_OBJECT:
            PickupBehavior.NULL_PICKUP_BEHAVIOR = PickupBehavior(CollidableCompositeLayer.getNullInstance(), 0)
        return PickupBehavior.NULL_PICKUP_BEHAVIOR
    

    @java_hints(ownerLayerInterface="CollidableCompositeLayer", countedIndex="int")
    def __init__(self, ownerLayerInterface, countedIndex):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        PickupBehavior._init_fields(self)
        self.ownerLayerInterface = ownerLayerInterface
        self.countedIndex = countedIndex
    

    @java_hints(pickupProcessorInterface="PickupProcessorInterface")
    def doPickup(self, pickupProcessorInterface):
        from ab.org.allbinary.game.health.HealthInterfaceCompositeInterface import HealthInterfaceCompositeInterface
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            healthInterfaceCompositeInterface = self.ownerLayerInterface
            if java_predicate(healthInterfaceCompositeInterface.getHealthInterface(), "isAlive"):
                pickupProcessorInterface.process(self.ownerLayerInterface)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "doPickup", e)
    

    @java_hints(pickupLayerInterface="PickedUpLayerInterface")
    def doPickupLayer(self, pickupLayerInterface):
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerTypeFactory import PickedUpLayerTypeFactory
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            pickedUpLayerInterfaceFactoryInterface = pickupLayerInterface.getPickedUpLayerInterfaceFactoryInterface()
            pickedUpLayerType = pickedUpLayerInterfaceFactoryInterface.getPickedUpLayerType()
            pickedUpLayerTypeFactory = PickedUpLayerTypeFactory.getInstance()
            if pickedUpLayerType is pickedUpLayerTypeFactory.BEAM or pickedUpLayerType is pickedUpLayerTypeFactory.MINE or pickedUpLayerType is pickedUpLayerTypeFactory.PROJECTILE or pickedUpLayerType is pickedUpLayerTypeFactory.ENHANCEMENT:
                self.add(pickedUpLayerInterfaceFactoryInterface)
            elif pickedUpLayerInterfaceFactoryInterface.getPickedUpLayerType() is pickedUpLayerTypeFactory.PART:
                collidableDestroyableDamageableLayer = self.ownerLayerInterface
                collidableDestroyableDamageableLayer.addPart(pickedUpLayerInterfaceFactoryInterface)
            elif pickedUpLayerType is pickedUpLayerTypeFactory.NONE:
                pass
            else:
                pickupProcessorInterface = pickedUpLayerInterfaceFactoryInterface
                self.doPickup(pickupProcessorInterface)
            pickupLayerInterface.setPickedUp()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putOE(commonStrings.EXCEPTION, self, "doPickup", e)
    

    @java_hints(countedPickedUpLayerInterfaceFactoryInterface="CountedPickedUpLayerInterfaceFactoryInterface")
    def add(self, countedPickedUpLayerInterfaceFactoryInterface):
        partIndex = countedPickedUpLayerInterfaceFactoryInterface.getId() + self.countedIndex
        self.addAt(countedPickedUpLayerInterfaceFactoryInterface, partIndex)
    

    @java_hints(countedPickedUpLayerInterfaceFactoryInterface="CountedPickedUpLayerInterfaceFactoryInterface", partIndex="int")
    def addAt(self, countedPickedUpLayerInterfaceFactoryInterface, partIndex):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.game.part.CountedLayerInterfaceFactoryPart import CountedLayerInterfaceFactoryPart
        collidableDestroyableDamageableLayer = self.ownerLayerInterface
        countedLayerInterfaceFactory = collidableDestroyableDamageableLayer.getPartInterfaceArray()[partIndex]
        countedLayerInterfaceFactory.setTotal(countedLayerInterfaceFactory.getTotal() + countedPickedUpLayerInterfaceFactoryInterface.getTotal())
    

    @java_hints(pickedUpLayerTypeArray="list[PickedUpLayerType]")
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
            while [index2 for index2 in (index2 - 1 if index2 > -1073741823 else (index2 - 1 if index2 != -2147483648 else 2147483647),)][0] >= 0:
                if countedPickedUpLayerInterfaceFactory.getPickedUpLayerType() is pickedUpLayerTypeArray[index2]:
                    if nextCountedLayerInterfaceFactory.getTotal() > 0:
                        return nextCountedLayerInterfaceFactory
        return CountedLayerInterfaceFactoryPart.NULL_COUNTED_LAYER_INTERFACE_FACTORY
    

    # throws Exception
    @java_hints(slotIndex="int")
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
                    currentSlot = currentSlot + 1 if currentSlot != 2147483647 else -2147483648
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

