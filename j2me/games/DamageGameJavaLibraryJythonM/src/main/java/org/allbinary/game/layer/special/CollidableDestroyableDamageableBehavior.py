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
# package org.allbinary.game.layer.special

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.collision.CollidableBaseBehavior import CollidableBaseBehavior


@java_inherited_overloads
class CollidableDestroyableDamageableBehavior(CollidableBaseBehavior):
    def _java_defaults(self):
        vars(self).setdefault("damageUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.game.combat.damage.DamageUtil import DamageUtil
        self.damageUtil = DamageUtil.getInstance()
    

    def __init__(self, collidable):
        CollidableDestroyableDamageableBehavior._java_defaults(self)
        super(CollidableDestroyableDamageableBehavior, self).__init__(collidable)
        CollidableDestroyableDamageableBehavior._init_fields(self)
    

    def isCollision(self, ownerLayer, collisionLayer):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        if ownerLayer.getGroupInterface()[0] != collisionLayer.getGroupInterface()[0]:
            return java_super_call(super(CollidableDestroyableDamageableBehavior, self), "isCollision", ownerLayer, collisionLayer)
        return False
    

    # throws Exception
    def collide(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        ownerCollidableDestroyableDamageableLayer = ownerLayer
        collidableDestroyableDamageableLayer = collidableInterfaceCompositeInterface
        ownerCollidableDestroyableDamageableLayer.damage(collidableDestroyableDamageableLayer.getDamage(0), 0)
    

    def isCollisionInterface(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        ForcedLogUtil.log("No Longer Used", self)
        return False
    

    # throws Exception
    def collideInterface(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        ForcedLogUtil.log("No Longer Used", self)
# from org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
# from org.allbinary.game.combat.damage.DamageUtil import DamageUtil
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil


