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
# package org.allbinary.ai

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.layer.LayerProcessor import LayerProcessor


@java_inherited_overloads
class OptimizedArtificialIntelligenceLayerProcessorForCollidableLayer(LayerProcessor):
    

    def __init__(self):
        from ab.org.allbinary.ai.OptimizedArtificialIntelligenceLayerManager import OptimizedArtificialIntelligenceLayerManager
        super(OptimizedArtificialIntelligenceLayerProcessorForCollidableLayer, self).__init__(OptimizedArtificialIntelligenceLayerManager())
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager", layerInterface="AllBinaryLayer", index="int")
    def processAt(self, allBinaryLayerManager, layerInterface, index):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        artificialIntelligenceCompositeInterface = layerInterface
        artificialIntelligenceCompositeInterface.getArtificialIntelligenceInterface().processAI(allBinaryLayerManager)
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer")
    def isProcessorLayer(self, layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        if layerInterface.implmentsArtificialIntelligenceCompositeInterface():
            return True
        else:
            return False
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


