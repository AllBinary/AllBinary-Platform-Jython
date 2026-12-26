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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MineLayerCircularStaticPool(object):
    WEAPON_LAYER_CIRCULAR_STATIC_POOL = None
    

    # throws Exception
    @staticmethod
    @java_hints(viewPositionFactoryInterface="ViewPositionFactoryInterface")
    def init(viewPositionFactoryInterface):
        from ab.org.allbinary.game.ag.layer.weapon.mine.MineCountedPickedUpLayerInterfaceFactory import MineCountedPickedUpLayerInterfaceFactory
        from ab.org.allbinary.game.ag.layer.weapon.mine.MineLayerFactory import MineLayerFactory
        from ab.org.allbinary.view.ViewPositionFactoryInterface import ViewPositionFactoryInterface
        MineCountedPickedUpLayerInterfaceFactory.init()
        MineLayerCircularStaticPool.WEAPON_LAYER_CIRCULAR_STATIC_POOL.initAllBinaryLayerCircularPool(MineLayerFactory(viewPositionFactoryInterface), 20)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
        return MineLayerCircularStaticPool.WEAPON_LAYER_CIRCULAR_STATIC_POOL
# from org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
# from org.allbinary.view.ViewPositionFactoryInterface import ViewPositionFactoryInterface


def _MineLayerCircularStaticPool_WEAPON_LAYER_CIRCULAR_STATIC_POOL():
    from ab.org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
    return WeaponLayerCircularPool()

lazy_static(MineLayerCircularStaticPool, "WEAPON_LAYER_CIRCULAR_STATIC_POOL", _MineLayerCircularStaticPool_WEAPON_LAYER_CIRCULAR_STATIC_POOL)

