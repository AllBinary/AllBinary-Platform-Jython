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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class CollisionHelper(object):

    def _init_fields(self):
        if "sourceLayerInterface" not in vars(self): self.sourceLayerInterface = None
    

    @java_hints(sourceLayerInterface="AllBinaryLayer")
    def __init__(self, sourceLayerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        CollisionHelper._init_fields(self)
        self.sourceLayerInterface = sourceLayerInterface
    

    @java_hints(layerInterface="CollidableCompositeLayer")
    def isCollidable(self, layerInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        return True
    

    def getOwnerLayerInterface(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return self.sourceLayerInterface
    

    @java_hints(sourceLayerInterface="AllBinaryLayer")
    def setOwnerLayerInterface(self, sourceLayerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.sourceLayerInterface = sourceLayerInterface
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


