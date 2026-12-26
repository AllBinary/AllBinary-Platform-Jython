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
# package org.allbinary.game.ag.layer.weapon.mine

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory


@java_inherited_overloads
class MineCountedPickedUpLayerInterfaceFactory(CountedPickedUpLayerInterfaceFactory):
    pickedUpLayerInterfaceFactoryInterface = None
    def _java_defaults(self):
        vars(self).setdefault("weaponLayerCircularStaticPool", None)
        vars(self).setdefault("weaponProperties", None)
        vars(self).setdefault("smallIntegerSingletonFactory", None)

    def _init_fields(self):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        self.weaponLayerCircularStaticPool = MineLayerCircularStaticPool.getInstance()
        self.weaponProperties = WeaponProperties(-1, -1, 0, 8000, ((int(10) + 32768) % 65536 - 32768))
        self.smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
    

    # throws Exception
    @staticmethod
    def init():
        MineCountedPickedUpLayerInterfaceFactory.pickedUpLayerInterfaceFactoryInterface = MineCountedPickedUpLayerInterfaceFactory()
    

    def __init__(self):
        MineCountedPickedUpLayerInterfaceFactory._java_defaults(self)
        from ab.org.allbinary.game.ag.layer.weapon.mine.MineWeaponResources import MineWeaponResources
        from ab.org.allbinary.game.ag.layer.weapon.mine.MineWeaponResources import MineWeaponResources
        from ab.org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
        from ab.org.allbinary.game.layer.pickup.IconLayerFactory import IconLayerFactory
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerTypeFactory import PickedUpLayerTypeFactory
        super(MineCountedPickedUpLayerInterfaceFactory, self).__init__(PickedUpLayerTypeFactory.getInstance().MINE, IconLayerFactory.getInstance(FeaturedAnimationInterfaceFactoryInterfaceFactory.getInstance().get(MineWeaponResources.getInstance().DROP_ICON_RESOURCE).getInstance(0), 10, 10), FeaturedAnimationInterfaceFactoryInterfaceFactory.getInstance().get(MineWeaponResources.getInstance().DROP_RESOURCE).getInstance(0))
        MineCountedPickedUpLayerInterfaceFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
        return MineCountedPickedUpLayerInterfaceFactory.pickedUpLayerInterfaceFactoryInterface
    

    def getTotal(self):
        return 3
    

    # throws Exception
    @java_hints(hashtable="ABHashtable[object, object]", x="int", y="int", z="int")
    def getNextInstance(self, hashtable, x, y, z):
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        sourceLayerInterface = hashtable.get(self.smallIntegerSingletonFactory.getAt(0))
        angle = hashtable.get(self.smallIntegerSingletonFactory.getAt(1))
        scoreableInterface = sourceLayerInterface
        return self.weaponLayerCircularStaticPool.getInstanceWeaponLayer(sourceLayerInterface, x, y, z, int(angle), 0, self.weaponProperties, scoreableInterface)
# from org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
# from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
# from org.allbinary.game.layer.pickup.IconLayerFactory import IconLayerFactory
# from org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
# from org.allbinary.game.layer.pickup.PickedUpLayerTypeFactory import PickedUpLayerTypeFactory
# from org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
# from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.util.ABHashtable import ABHashtable
from ab.org.allbinary.game.ag.layer.weapon.mine.MineLayerCircularStaticPool import MineLayerCircularStaticPool


def _MineCountedPickedUpLayerInterfaceFactory_pickedUpLayerInterfaceFactoryInterface():
    from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
    return CountedPickedUpLayerInterfaceFactory.NULL_COUNTED_PICKUP_LAYER_FACTORY

lazy_static(MineCountedPickedUpLayerInterfaceFactory, "pickedUpLayerInterfaceFactoryInterface", _MineCountedPickedUpLayerInterfaceFactory_pickedUpLayerInterfaceFactoryInterface)

