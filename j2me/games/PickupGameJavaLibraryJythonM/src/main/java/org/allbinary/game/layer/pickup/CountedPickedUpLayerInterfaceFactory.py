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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactory import PickedUpLayerInterfaceFactory
from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactoryInterface import CountedPickedUpLayerInterfaceFactoryInterface


@java_inherited_overloads
class CountedPickedUpLayerInterfaceFactory(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(PickedUpLayerInterfaceFactory, CountedPickedUpLayerInterfaceFactoryInterface))
    NULL_COUNTED_PICKUP_LAYER_FACTORY = None
    def _java_defaults(self):
        vars(self).setdefault("id", 0)

    def _init_fields(self):
        if "id" not in vars(self): self.id = 0
    

    @java_hints(pickeUpLayerType="PickedUpLayerType", iconLayer="IconLayer", animationInterface="Animation")
    def __init__(self, pickeUpLayerType, iconLayer, animationInterface):
        CountedPickedUpLayerInterfaceFactory._java_defaults(self)
        from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactoryPool import CountedPickedUpLayerInterfaceFactoryPool
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(CountedPickedUpLayerInterfaceFactory, self).__init__(pickeUpLayerType, iconLayer, animationInterface)
        CountedPickedUpLayerInterfaceFactory._init_fields(self)
        list_ = CountedPickedUpLayerInterfaceFactoryPool.getInstance().getList()
        self.id = list_.size()
        list_.add(self)
    

    # throws Exception
    @java_hints(hashtable="ABHashtable[object, object]", x="int", y="int", z="int")
    def getNextInstance(self, hashtable, x, y, z):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        raise Exception(CommonStrings.getInstance().NOT_IMPLEMENTED)
    

    def getTotal(self):
        return -1
    

    def getId(self):
        return self.id
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _CountedPickedUpLayerInterfaceFactory_NULL_COUNTED_PICKUP_LAYER_FACTORY():
    from ab.org.allbinary.game.layer.pickup.PickedUpLayerTypeFactory import PickedUpLayerTypeFactory
    from ab.org.allbinary.game.layer.pickup.IconLayer import IconLayer
    from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
    return CountedPickedUpLayerInterfaceFactory(PickedUpLayerTypeFactory.getInstance().NONE, IconLayer.NULL_ICON_LAYER, NullAnimationFactory.getFactoryInstance().getInstance(0))

lazy_static(CountedPickedUpLayerInterfaceFactory, "NULL_COUNTED_PICKUP_LAYER_FACTORY", _CountedPickedUpLayerInterfaceFactory_NULL_COUNTED_PICKUP_LAYER_FACTORY)

