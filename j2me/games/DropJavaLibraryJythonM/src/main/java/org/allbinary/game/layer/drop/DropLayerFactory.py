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
# package org.allbinary.game.layer.drop

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DropLayerFactory(object):
    DROP_LAYER_FACTORY = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.list_ = BasicArrayListD()
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
    

    def __init__(self):
        DropLayerFactory._init_fields(self)
    

    def clear(self):
        self.list_.clear()
    

    @staticmethod
    def getInstance():
        return DropLayerFactory.DROP_LAYER_FACTORY
    

    def getSize(self):
        return self.list_.size()
    

    def getRandomInstance(self):
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
        return self.basicArrayListUtil.getRandom(self.list_)
    

    @java_hints(layerInterfaceFactoryInterface="PickedUpLayerInterfaceFactoryInterface")
    def add(self, layerInterfaceFactoryInterface):
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
        self.list_.add(layerInterfaceFactoryInterface)
    

    def getList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.list_
# from org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


def _DropLayerFactory_DROP_LAYER_FACTORY():
    return DropLayerFactory()

lazy_static(DropLayerFactory, "DROP_LAYER_FACTORY", _DropLayerFactory_DROP_LAYER_FACTORY)

