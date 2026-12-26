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
# package org.allbinary.game.ag.layer.pickup

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.pickup.PickupLayer import PickupLayer
from ab.org.allbinary.game.tick.TickableInterface import TickableInterface


@java_inherited_overloads
class FallingPickupLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(PickupLayer, TickableInterface))
    NAME = "FallingPickupLayer"
    

    @java_hints(remoteInfo="RemoteInfo")
    def __init__(self, remoteInfo):
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.view.ViewPosition import ViewPosition
        super(FallingPickupLayer, self).__init__(FallingPickupLayer.NAME, remoteInfo, 0, CountedPickedUpLayerInterfaceFactory.NULL_COUNTED_PICKUP_LAYER_FACTORY, NullAnimationFactory.getFactoryInstance().getInstance(0), Rectangle(PointFactory.getInstance().ZERO_ZERO, 0, 0), ViewPosition.getInstanceD())
    

    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        self.setPosition(self.x, (_jw if [_jw for _jw in (self.y + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.z)
    

    def implmentsTickableInterface(self):
        return True
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
# from org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.view.ViewPosition import ViewPosition


