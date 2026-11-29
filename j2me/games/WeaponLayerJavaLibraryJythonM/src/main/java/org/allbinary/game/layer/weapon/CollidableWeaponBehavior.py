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
# package org.allbinary.game.layer.weapon

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableBehavior import CollidableDestroyableDamageableBehavior


@java_inherited_overloads
class CollidableWeaponBehavior(CollidableDestroyableDamageableBehavior):
    NULL_COLLIDABLE_WEAPON_BEHAVIOR = None
    def _java_defaults(self):
        vars(self).setdefault("collided", False)
        vars(self).setdefault("collisionHelper", None)

    def _init_fields(self):
        if "collided" not in vars(self): self.collided = False
        if "collisionHelper" not in vars(self): self.collisionHelper = None
    

    @staticmethod
    def getNullInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if CollidableWeaponBehavior.NULL_COLLIDABLE_WEAPON_BEHAVIOR == NullUtil.getInstance().NULL_OBJECT:
            CollidableWeaponBehavior.NULL_COLLIDABLE_WEAPON_BEHAVIOR = CollidableWeaponBehavior(False)
        return CollidableWeaponBehavior.NULL_COLLIDABLE_WEAPON_BEHAVIOR
    

    def __init__(self, collidable):
        CollidableWeaponBehavior._java_defaults(self)
        from ab.org.allbinary.game.collision.CollidableHelperFactory import CollidableHelperFactory
        super(CollidableWeaponBehavior, self).__init__(collidable)
        CollidableWeaponBehavior._init_fields(self)
        self.setCollided(False)
        self.setCollidable(True)
        self.collisionHelper = CollidableHelperFactory.getInstance()
    

    def init(self, sourceLayerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.setCollided(False)
        self.collisionHelper.setOwnerLayerInterface(sourceLayerInterface)
    

    def isCollision(self, ownerLayer, collisionLayer):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        if self.collisionHelper.isCollidable(collisionLayer):
            if ownerLayer.getGroupInterface()[0] != collisionLayer.getGroupInterface()[0]:
                return java_super_call(super(CollidableWeaponBehavior, self), "isCollision", ownerLayer, collisionLayer)
        return False
    

    # throws Exception
    def collide(self, ownerLayer, collisionLayer):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        java_super_call(super(CollidableWeaponBehavior, self), "collide", ownerLayer, collisionLayer)
        self.collided = True
    

    def isCollisionInterface(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        if self.collisionHelper.isCollidable(collidableInterfaceCompositeInterface):
            layerInterface = collidableInterfaceCompositeInterface
            if ownerLayer.getGroupInterface()[0] != layerInterface.getGroupInterface()[0]:
                if self.layerCollisionUtil.isCollision(ownerLayer, layerInterface):
                    return True
        return False
    

    # throws Exception
    def collideInterface(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
        from ab.org.allbinary.game.combat.damage.DamageableInterface import DamageableInterface
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        ownerDamageableInterface = ownerLayer
        damageableInterface = collidableInterfaceCompositeInterface
        self.damageUtil.process(ownerDamageableInterface, damageableInterface)
        self.collided = True
    

    def getCollisionTypeWith(self, layerInterface):
        from ab.org.allbinary.game.collision.CollisionType import CollisionType
        from ab.org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return CollisionTypeFactory.getInstance().COLLISION
    

    def isCollided(self):
        return self.collided
    

    def setCollided(self, collided):
        self.collided = collided
# from org.allbinary.game.collision.CollidableHelperFactory import CollidableHelperFactory
# from org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
# from org.allbinary.game.collision.CollisionHelper import CollisionHelper
# from org.allbinary.game.collision.CollisionType import CollisionType
# from org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory
# from org.allbinary.game.combat.damage.DamageableInterface import DamageableInterface
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.NullUtil import NullUtil


def _CollidableWeaponBehavior_NULL_COLLIDABLE_WEAPON_BEHAVIOR():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(CollidableWeaponBehavior, "NULL_COLLIDABLE_WEAPON_BEHAVIOR", _CollidableWeaponBehavior_NULL_COLLIDABLE_WEAPON_BEHAVIOR)

