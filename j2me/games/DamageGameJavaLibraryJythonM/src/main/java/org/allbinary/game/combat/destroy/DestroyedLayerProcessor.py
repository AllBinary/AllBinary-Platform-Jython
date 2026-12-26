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
# package org.allbinary.game.combat.destroy

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.layer.BasicLayerProcessor import BasicLayerProcessor


@java_inherited_overloads
class DestroyedLayerProcessor(BasicLayerProcessor):
    DESTROYED_LAYER_PROCESSOR = None
    

    def __init__(self):
        super(DestroyedLayerProcessor, self).__init__()
    

    @staticmethod
    def init():
        DestroyedLayerProcessor.DESTROYED_LAYER_PROCESSOR = DestroyedLayerProcessor()
    

    @staticmethod
    def getInstance():
        return DestroyedLayerProcessor.DESTROYED_LAYER_PROCESSOR
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def process(self, allBinaryLayerManager):
        from ab.org.allbinary.game.combat.destroy.event.DestroyEventCircularStaticPool import DestroyEventCircularStaticPool
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEvent import DestroyedEvent
        from ab.org.allbinary.game.combat.destroy.event.DestroyedEventHandler import DestroyedEventHandler
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = self.getList()
        size = list_.size()
        destroyedEventHandler = DestroyedEventHandler.getInstance()
        destroyEventCircularStaticPool = DestroyEventCircularStaticPool.getInstance()
        destroyedEvent = None
        layerInterface = None
        for index in range(0, size):
            layerInterfaceCanBeNull = list_.objectArray[index]
            if layerInterfaceCanBeNull is not None:
                layerInterface = layerInterfaceCanBeNull
                allBinaryLayerManager.remove(layerInterface)
                destroyedEvent = destroyEventCircularStaticPool.getInstanceForLayer(layerInterface)
                destroyedEventHandler.fireEvent(destroyedEvent)
                layerInterface.release()
            else:
                commonStrings = CommonStrings.getInstance()
        list_.clear()
# from org.allbinary.game.combat.destroy.event.DestroyEventCircularStaticPool import DestroyEventCircularStaticPool
# from org.allbinary.game.combat.destroy.event.DestroyedEvent import DestroyedEvent
# from org.allbinary.game.combat.destroy.event.DestroyedEventHandler import DestroyedEventHandler
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _DestroyedLayerProcessor_DESTROYED_LAYER_PROCESSOR():
    return BasicLayerProcessor.NULL_LAYER_PROCESSOR

lazy_static(DestroyedLayerProcessor, "DESTROYED_LAYER_PROCESSOR", _DestroyedLayerProcessor_DESTROYED_LAYER_PROCESSOR)

