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
# package org.allbinary.game.ag.layer.pickup.health

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactory import PickedUpLayerInterfaceFactory
from ab.org.allbinary.game.layer.pickup.PickupProcessorInterface import PickupProcessorInterface


@java_inherited_overloads
class HealPickedUpLayerInterfaceFactory(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(PickedUpLayerInterfaceFactory, PickupProcessorInterface))
    pickedUpLayerInterfaceFactoryInterface = None
    def _java_defaults(self):
        vars(self).setdefault("pool", None)

    def _init_fields(self):
        self.pool = HealLayerCircularStaticPool(HealLayerFactory(), 1)
    

    # throws Exception
    @staticmethod
    def init():
        HealPickedUpLayerInterfaceFactory.pickedUpLayerInterfaceFactoryInterface = HealPickedUpLayerInterfaceFactory()
    

    def __init__(self):
        HealPickedUpLayerInterfaceFactory._java_defaults(self)
        from ab.org.allbinary.game.ag.layer.pickup.health.HealthResources import HealthResources
        from ab.org.allbinary.game.ag.layer.pickup.health.HealthResources import HealthResources
        from ab.org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
        from ab.org.allbinary.game.layer.pickup.IconLayerFactory import IconLayerFactory
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerTypeFactory import PickedUpLayerTypeFactory
        super(HealPickedUpLayerInterfaceFactory, self).__init__(PickedUpLayerTypeFactory.getInstance().HEAL, IconLayerFactory.getInstance(FeaturedAnimationInterfaceFactoryInterfaceFactory.getInstance().get(HealthResources.getInstance().RESOURCE).getInstance(0), 10, 10), FeaturedAnimationInterfaceFactoryInterfaceFactory.getInstance().get(HealthResources.getInstance().RESOURCE).getInstance(0))
        HealPickedUpLayerInterfaceFactory._init_fields(self)
    

    def getTotal(self):
        return 1
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
        return HealPickedUpLayerInterfaceFactory.pickedUpLayerInterfaceFactoryInterface
    

    # throws Exception
    @java_hints(sourceLayerInterface="AllBinaryLayer")
    def process(self, sourceLayerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.pool.visit(sourceLayerInterface)
# from org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
# from org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
# from org.allbinary.game.layer.pickup.IconLayerFactory import IconLayerFactory
# from org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
# from org.allbinary.game.layer.pickup.PickedUpLayerTypeFactory import PickedUpLayerTypeFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
from ab.org.allbinary.game.ag.layer.pickup.health.HealLayerCircularStaticPool import HealLayerCircularStaticPool
from ab.org.allbinary.game.ag.layer.pickup.health.HealLayerFactory import HealLayerFactory


def _HealPickedUpLayerInterfaceFactory_pickedUpLayerInterfaceFactoryInterface():
    from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
    from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
    return CountedPickedUpLayerInterfaceFactory.NULL_COUNTED_PICKUP_LAYER_FACTORY

lazy_static(HealPickedUpLayerInterfaceFactory, "pickedUpLayerInterfaceFactoryInterface", _HealPickedUpLayerInterfaceFactory_pickedUpLayerInterfaceFactoryInterface)

