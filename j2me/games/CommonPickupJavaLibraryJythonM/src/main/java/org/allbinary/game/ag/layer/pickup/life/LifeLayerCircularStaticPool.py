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
# package org.allbinary.game.ag.layer.pickup.life

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.layer.AllBinaryLayerCircularPool import AllBinaryLayerCircularPool


@java_inherited_overloads
class LifeLayerCircularStaticPool(AllBinaryLayerCircularPool):
    

    @java_hints(allbinaryLayerFactoryInterface="AllBinaryLayerFactoryInterface", total="int")
    def __init__(self, allbinaryLayerFactoryInterface, total):
        from ab.org.allbinary.layer.AllBinaryLayerFactoryInterface import AllBinaryLayerFactoryInterface
        super(LifeLayerCircularStaticPool, self).__init__()
        java_super_call(super(LifeLayerCircularStaticPool, self), "initAllBinaryLayerCircularPool", allbinaryLayerFactoryInterface, total)
    

    # throws Exception
    @java_hints(sourceLayerInterface="AllBinaryLayer")
    def visit(self, sourceLayerInterface):
        from ab.org.allbinary.game.ag.life.Life import Life
        from ab.org.allbinary.game.ag.life.LifeInterfaceCompositeInterface import LifeInterfaceCompositeInterface
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        lifeLayer = self.getNextInstance()
        lifeInterfaceCompositeInterface = sourceLayerInterface
        lifeInterface = lifeInterfaceCompositeInterface.getLifeInterface()
        lifeLayer.visit(lifeInterface)
# from org.allbinary.game.ag.life.Life import Life
# from org.allbinary.game.ag.life.LifeInterfaceCompositeInterface import LifeInterfaceCompositeInterface
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerFactoryInterface import AllBinaryLayerFactoryInterface


