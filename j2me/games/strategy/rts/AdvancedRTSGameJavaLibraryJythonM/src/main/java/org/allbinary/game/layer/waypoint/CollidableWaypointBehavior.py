# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer.waypoint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.CollidableRTSBehavior import CollidableRTSBehavior


@java_inherited_overloads
class CollidableWaypointBehavior(CollidableRTSBehavior):
    

    @java_hints(collidable="bool")
    def __init__(self, collidable):
        super(CollidableWaypointBehavior, self).__init__(collidable)
    

    @java_hints(ownerLayer="CollidableCompositeLayer", collisionLayer="CollidableCompositeLayer")
    def isCollision(self, ownerLayer, collisionLayer):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        return False
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", collisionLayer="CollidableCompositeLayer")
    def collide(self, ownerLayer, collisionLayer):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        pass
    

    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterface="CollidableInterfaceCompositeInterface")
    def isCollisionInterface(self, ownerLayer, collidableInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
        return False
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterface="CollidableInterfaceCompositeInterface")
    def collideInterface(self, ownerLayer, collidableInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
        pass
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface


