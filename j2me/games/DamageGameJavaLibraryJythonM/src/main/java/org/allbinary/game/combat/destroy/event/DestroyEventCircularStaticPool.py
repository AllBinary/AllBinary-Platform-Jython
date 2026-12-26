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
# package org.allbinary.game.combat.destroy.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DestroyEventCircularStaticPool(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.util.event.AllBinaryEventCircularPool import AllBinaryEventCircularPool
        self.EVENT_POOL = AllBinaryEventCircularPool(20)
    

    @staticmethod
    def getInstance():
        return DestroyEventCircularStaticPool.instance
    

    def __init__(self):
        DestroyEventCircularStaticPool._init_fields(self)
    

    @java_hints(combatGameCanvas="AllBinaryGameCanvas")
    def init(self, combatGameCanvas):
        from ab.org.allbinary.game.combat.destroy.event.DestroyEventFactory import DestroyEventFactory
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        self.EVENT_POOL.initAllBinaryEventCircularPool(DestroyEventFactory(combatGameCanvas))
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer")
    def getInstanceForLayer(self, layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        destroyedEvent = self.EVENT_POOL.getNextInstance()
        destroyedEvent.setLayerInterfaceForCircularStaticPool(layerInterface)
        return destroyedEvent
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.util.event.AllBinaryEventCircularPool import AllBinaryEventCircularPool


def _DestroyEventCircularStaticPool_instance():
    return DestroyEventCircularStaticPool()

lazy_static(DestroyEventCircularStaticPool, "instance", _DestroyEventCircularStaticPool_instance)

