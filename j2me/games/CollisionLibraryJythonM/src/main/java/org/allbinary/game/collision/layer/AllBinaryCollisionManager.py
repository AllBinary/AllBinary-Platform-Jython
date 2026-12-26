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
# package org.allbinary.game.collision.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AllBinaryCollisionManager(object):
    allBinaryCollisionManager = None
    

    def __init__(self):
        pass
    

    @staticmethod
    def getInstance():
        return AllBinaryCollisionManager.allBinaryCollisionManager
    

    # throws Exception
    @java_hints(layerManager="LayerManager", collidableInterfaceCompositeInterface="CollidableInterfaceCompositeInterface", startIndex="int")
    def process(self, layerManager, collidableInterfaceCompositeInterface, startIndex):
        from ab.org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
        from ab.org.allbinary.layer.LayerManager import LayerManager
        size = layerManager.getSize()
        for index in range((_jw if [_jw for _jw in (startIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), size):
            collidableInterfaceCompositeInterface2 = layerManager.getLayerAt(index)
            self.collide(layerManager, collidableInterfaceCompositeInterface, collidableInterfaceCompositeInterface2)
    

    # throws Exception
    @java_hints(layerManager="LayerManager", collidableInterfaceCompositeInterface="CollidableInterfaceCompositeInterface", collidableInterfaceCompositeInterface2="CollidableInterfaceCompositeInterface")
    def collide(self, layerManager, collidableInterfaceCompositeInterface, collidableInterfaceCompositeInterface2):
        from ab.org.allbinary.game.collision.CollidableBaseBehavior import CollidableBaseBehavior
        from ab.org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.layer.LayerManager import LayerManager
        collidableBase2 = collidableInterfaceCompositeInterface2.getCollidableInferface()
        collidableBase = collidableInterfaceCompositeInterface.getCollidableInferface()
        if collidableBase2.isCollidable(collidableInterfaceCompositeInterface):
            if collidableBase.isCollisionInterface(collidableInterfaceCompositeInterface, collidableInterfaceCompositeInterface2):
                collidableBase.collideInterface(collidableInterfaceCompositeInterface, collidableInterfaceCompositeInterface2)
                collidableBase2.collideInterface(collidableInterfaceCompositeInterface, collidableInterfaceCompositeInterface)
# from org.allbinary.game.collision.CollidableBaseBehavior import CollidableBaseBehavior
# from org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.layer.LayerManager import LayerManager


def _AllBinaryCollisionManager_allBinaryCollisionManager():
    return AllBinaryCollisionManager()

lazy_static(AllBinaryCollisionManager, "allBinaryCollisionManager", _AllBinaryCollisionManager_allBinaryCollisionManager)

