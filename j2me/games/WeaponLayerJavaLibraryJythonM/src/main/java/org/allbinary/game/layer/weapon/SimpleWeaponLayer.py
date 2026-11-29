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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.layer.weapon.WeaponLayer import WeaponLayer


@java_inherited_overloads
class SimpleWeaponLayer(WeaponLayer):
    

    # throws Exception
    @staticmethod
    def createDestroyed():
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
        from ab.org.allbinary.animation.NullIndexedAnimationFactory import NullIndexedAnimationFactory
        from ab.org.allbinary.game.combat.damage.ExplosionResources import ExplosionResources
        return FeaturedAnimationInterfaceFactoryInterfaceFactory.getInstance().getProcedural(ExplosionResources.getInstance().THIRD_EXPLOSION_RESOURCE).getInstanceAnimation(NullIndexedAnimationFactory.getFactoryInstance().getInstance(0))
    

    def __init__(self, name, remoteInfo, multiPlayerType, movement, animationInterface, destroyedAnimationInterface, rectangle, viewPosition):
        from ab.org.allbinary.game.layer.weapon.CollidableWeaponBehavior import CollidableWeaponBehavior
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.physics.movement.Movement import Movement
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(SimpleWeaponLayer, self).__init__(name, remoteInfo, multiPlayerType, movement, animationInterface, destroyedAnimationInterface, rectangle, viewPosition)
        self.setCollidableInferface(CollidableWeaponBehavior(True))
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
# from org.allbinary.animation.NullIndexedAnimationFactory import NullIndexedAnimationFactory
# from org.allbinary.game.combat.damage.ExplosionResources import ExplosionResources
# from org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.physics.movement.Movement import Movement
# from org.allbinary.view.ViewPositionBase import ViewPositionBase


