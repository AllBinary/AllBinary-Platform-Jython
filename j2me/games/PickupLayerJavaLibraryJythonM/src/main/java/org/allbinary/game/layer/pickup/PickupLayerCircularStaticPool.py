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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.layer.AllBinaryLayerCircularPool import AllBinaryLayerCircularPool


@java_inherited_overloads
class PickupLayerCircularStaticPool(AllBinaryLayerCircularPool):
    SINGLETON = None
    

    def __init__(self):
        super(PickupLayerCircularStaticPool, self).__init__()
    

    @staticmethod
    def getInstance():
        return PickupLayerCircularStaticPool.SINGLETON
    

    # throws Exception
    def getInstanceXYZ(self, pickedUpLayerInterfaceFactoryInterface, x, y, z):
        pickupLayer = self.getNextInstance()
        pickupLayer.initXYZ(x, y, z)
        pickupLayer.init(pickedUpLayerInterfaceFactoryInterface, pickedUpLayerInterfaceFactoryInterface.getAnimationInterface())
        return pickupLayer


def _PickupLayerCircularStaticPool_SINGLETON():
    return PickupLayerCircularStaticPool()

lazy_static(PickupLayerCircularStaticPool, "SINGLETON", _PickupLayerCircularStaticPool_SINGLETON)

