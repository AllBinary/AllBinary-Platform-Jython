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
# package org.allbinary.game.collision

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.layer.LayerProcessor import LayerProcessor


@java_inherited_overloads
class OptimizedAllBinaryCollisionLayerProcessorForCollidableLayer(LayerProcessor):
    

    def __init__(self):
        from ab.org.allbinary.game.collision.OptimizedAllBinaryCollisionLayerManager import OptimizedAllBinaryCollisionLayerManager
        super(OptimizedAllBinaryCollisionLayerProcessorForCollidableLayer, self).__init__(OptimizedAllBinaryCollisionLayerManager())
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager", layerInterface="AllBinaryLayer", startIndex="int")
    def processAt(self, allBinaryLayerManager, layerInterface, startIndex):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.layer.LayerManager import LayerManager
        collidableInterfaceCompositeInterface = layerInterface
        collidableBase = collidableInterfaceCompositeInterface.getCollidableInferface()
        if collidableBase.isCollidable(collidableInterfaceCompositeInterface):
            layerManager = self.getLayerManager()
            size = layerManager.getSize()
            collidableInterfaceCompositeInterface2 = None
            collidableBase2 = None
            for index in range((_jw if [_jw for _jw in (startIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), size):
                collidableInterfaceCompositeInterface2 = layerManager.getLayerAt(index)
                collidableBase2 = collidableInterfaceCompositeInterface2.getCollidableInferface()
                if collidableBase2.isCollidable(collidableInterfaceCompositeInterface) and collidableBase.isCollision(collidableInterfaceCompositeInterface, collidableInterfaceCompositeInterface2):
                    collidableBase.collide(collidableInterfaceCompositeInterface, collidableInterfaceCompositeInterface2)
                    collidableBase2.collide(collidableInterfaceCompositeInterface2, collidableInterfaceCompositeInterface)
    

    @java_hints(layerInterface="AllBinaryLayer")
    def isProcessorLayer(self, layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        if layerInterface.implmentsCollidableInterface():
            return True
        else:
            return False
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.layer.LayerManager import LayerManager


