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
from ab.org.allbinary.layer.NamedInterface import NamedInterface


# Java interface
@java_inherited_overloads
class CollidableInterface(NamedInterface):
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer")
    def isCollidable(self, ownerLayer):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterfaceCompositeInterface="CollidableCompositeLayer")
    def isCollision(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterfaceCompositeInterface="CollidableCompositeLayer")
    def collide(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        raise NotImplementedError()
    

    @java_hints(layerInterface="AllBinaryLayer")
    def getCollisionTypeWith(self, layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        raise NotImplementedError()
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


