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
from ab.org.allbinary.game.collision.CollisionHelper import CollisionHelper


@java_inherited_overloads
class SourceCollisionHelper(CollisionHelper):
    

    @java_hints(layerInterface="AllBinaryLayer")
    def __init__(self, layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(SourceCollisionHelper, self).__init__(layerInterface)
    

    @java_hints(layerInterface="CollidableCompositeLayer")
    def isCollidable(self, layerInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        if self.sourceLayerInterface is not layerInterface:
            return True
        return False
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


