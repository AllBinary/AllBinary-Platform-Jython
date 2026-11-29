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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableBehavior import CollidableDestroyableDamageableBehavior


@java_inherited_overloads
class CollidableRTSBehavior(CollidableDestroyableDamageableBehavior):
    

    def __init__(self, collidable):
        super(CollidableRTSBehavior, self).__init__(collidable)
    

    def isCollision(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.collision.CollisionType import CollisionType
        from ab.org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory
        collisionTypeFactory = CollisionTypeFactory.getInstance()
        collisionType = collidableInterfaceCompositeInterface.getCollidableInferface().getCollisionTypeWith(ownerLayer)
        if collisionType == collisionTypeFactory.PICKUP:
            pass
        elif collisionType == collisionTypeFactory.COLLISION:
            return java_super_call(super(CollidableRTSBehavior, self), "isCollision", ownerLayer, collidableInterfaceCompositeInterface)
        else:
            if collidableInterfaceCompositeInterface.getX2() <= ownerLayer.getXP() or collidableInterfaceCompositeInterface.getY2() <= ownerLayer.getYP() or collidableInterfaceCompositeInterface.getYP() >= ownerLayer.getY2() or collidableInterfaceCompositeInterface.getXP() >= ownerLayer.getX2():
                return False
            else:
                return True
        return False
    

    # throws Exception
    def collide(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.collision.CollisionType import CollisionType
        from ab.org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory
        collisionTypeFactory = CollisionTypeFactory.getInstance()
        collisionType = collidableInterfaceCompositeInterface.getCollidableInferface().getCollisionTypeWith(ownerLayer)
        if collisionType == collisionTypeFactory.PICKUP:
            pass
        elif collisionType == collisionTypeFactory.COLLISION:
            java_super_call(super(CollidableRTSBehavior, self), "collide", ownerLayer, collidableInterfaceCompositeInterface)
        else:
            self.collideNone(ownerLayer, collidableInterfaceCompositeInterface)
    

    # throws Exception
    def collideNone(self, ownerLayer, collidableInterface):
        pass
# from org.allbinary.game.collision.CollisionType import CollisionType
# from org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory


