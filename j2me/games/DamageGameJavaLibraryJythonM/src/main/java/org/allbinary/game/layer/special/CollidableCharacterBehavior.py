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
from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableBehavior import CollidableDestroyableDamageableBehavior


@java_inherited_overloads
class CollidableCharacterBehavior(CollidableDestroyableDamageableBehavior):
    

    def __init__(self, collidable):
        super(CollidableCharacterBehavior, self).__init__(collidable)
    

    # throws Exception
    def collide(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.collision.CollisionType import CollisionType
        from ab.org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterface import PickedUpLayerInterface
        collisionTypeFactory = CollisionTypeFactory.getInstance()
        collisionType = collidableInterfaceCompositeInterface.getCollidableInferface().getCollisionTypeWith(ownerLayer)
        if collisionType == collisionTypeFactory.PICKUP:
            collidableDestroyableDamageableLayer = ownerLayer
            collidableDestroyableDamageableLayer.getPickupBehavior().doPickupLayer(collidableInterfaceCompositeInterface)
        else:
            java_super_call(super(CollidableCharacterBehavior, self), "collide", ownerLayer, collidableInterfaceCompositeInterface)
    

    # throws Exception
    def collideInterface(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        ForcedLogUtil.log(self.commonStrings.NOT_IMPLEMENTED, self)
# from org.allbinary.game.collision.CollidableInterfaceCompositeInterface import CollidableInterfaceCompositeInterface
# from org.allbinary.game.collision.CollisionType import CollisionType
# from org.allbinary.game.collision.CollisionTypeFactory import CollisionTypeFactory
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.game.layer.pickup.PickedUpLayerInterface import PickedUpLayerInterface
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil


