# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableBehavior import CollidableDestroyableDamageableBehavior


@java_inherited_overloads
class CollidableRTSBehavior(CollidableDestroyableDamageableBehavior):
    

    @java_hints(collidable="bool")
    def __init__(self, collidable):
        super(CollidableRTSBehavior, self).__init__(collidable)
    

    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterfaceCompositeInterface="CollidableCompositeLayer")
    def isCollision(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.collision.CollisionType import CollisionType
        from ab.org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory
        collisionTypeFactory = CollisionTypeFactory.getInstance()
        collisionType = collidableInterfaceCompositeInterface.getCollidableInferface().getCollisionTypeWith(ownerLayer)
        if collisionType is collisionTypeFactory.PICKUP:
            pass
        elif collisionType is collisionTypeFactory.COLLISION:
            return java_super_call(super(CollidableRTSBehavior, self), "isCollision", ownerLayer, collidableInterfaceCompositeInterface)
        else:
            if collidableInterfaceCompositeInterface.getX2() <= ownerLayer.getXP() or collidableInterfaceCompositeInterface.getY2() <= ownerLayer.getYP() or collidableInterfaceCompositeInterface.getYP() >= ownerLayer.getY2() or collidableInterfaceCompositeInterface.getXP() >= ownerLayer.getX2():
                return False
            else:
                return True
        return False
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterfaceCompositeInterface="CollidableCompositeLayer")
    def collide(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.collision.CollisionType import CollisionType
        from ab.org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory
        collisionTypeFactory = CollisionTypeFactory.getInstance()
        collisionType = collidableInterfaceCompositeInterface.getCollidableInferface().getCollisionTypeWith(ownerLayer)
        if collisionType is collisionTypeFactory.PICKUP:
            pass
        elif collisionType is collisionTypeFactory.COLLISION:
            java_super_call(super(CollidableRTSBehavior, self), "collide", ownerLayer, collidableInterfaceCompositeInterface)
        else:
            self.collideNone(ownerLayer, collidableInterfaceCompositeInterface)
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterface="CollidableCompositeLayer")
    def collideNone(self, ownerLayer, collidableInterface):
        pass
# from org.allbinary.game.collision.CollisionType import CollisionType
# from org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory


