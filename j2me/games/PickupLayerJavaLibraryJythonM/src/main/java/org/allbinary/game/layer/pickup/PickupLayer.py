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
# package org.allbinary.game.layer.pickup

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.multiplayer.layer.MultiPlayerGameLayer import MultiPlayerGameLayer
from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterface import PickedUpLayerInterface
from ab.org.allbinary.game.layer.pickup.PickupableInterface import PickupableInterface


@java_inherited_overloads
class PickupLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(MultiPlayerGameLayer, PickedUpLayerInterface, PickupableInterface))
    def _java_defaults(self):
        vars(self).setdefault("pickedUpLayerInterfaceFactoryInterface", None)
        vars(self).setdefault("destroyed", False)
        vars(self).setdefault("animationInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        self.pickedUpLayerInterfaceFactoryInterface = CountedPickedUpLayerInterfaceFactory.NULL_COUNTED_PICKUP_LAYER_FACTORY
        if "destroyed" not in vars(self): self.destroyed = False
        self.animationInterface = NullAnimationFactory.getFactoryInstance().getInstance(0)
    

    @java_hints(name="str", remoteInfo="RemoteInfo", total="int", pickedUpLayerInterfaceFactoryInterface="PickedUpLayerInterfaceFactoryInterface", animationInterface="Animation", rectangle="Rectangle", viewPosition="ViewPositionBase")
    def __init__(self, name, remoteInfo, total, pickedUpLayerInterfaceFactoryInterface, animationInterface, rectangle, viewPosition):
        PickupLayer._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.collision.CollidableAlwaysPickupNeverCollideBehaviorFactory import CollidableAlwaysPickupNeverCollideBehaviorFactory
        from ab.org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(PickupLayer, self).__init__(remoteInfo, BasicGroupFactory.getInstance().NONE_ARRAY, name, rectangle, viewPosition)
        PickupLayer._init_fields(self)
        self.setCollidableInferface(CollidableAlwaysPickupNeverCollideBehaviorFactory.getInstance().createBehavior())
        self.setLayerWidth(10)
        self.setLayerHeight(10)
        self.init(pickedUpLayerInterfaceFactoryInterface, animationInterface)
    

    @java_hints(pickedUpLayerInterfaceFactoryInterface="PickedUpLayerInterfaceFactoryInterface", animationInterface="Animation")
    def init(self, pickedUpLayerInterfaceFactoryInterface, animationInterface):
        from ab.org.allbinary.animation.Animation import Animation
        self.pickedUpLayerInterfaceFactoryInterface = pickedUpLayerInterfaceFactoryInterface
        self.animationInterface = animationInterface
        self.setDestroyed(False)
    

    @java_hints(x="int", y="int", z="int")
    def initXYZ(self, x, y, z):
        self.setPosition(x, y, z)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        viewPosition = self.getViewPosition()
        viewX = viewPosition.getX()
        viewY = viewPosition.getY()
        self.animationInterface.paintXY(graphics, viewX, viewY)
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        viewPosition = self.getViewPosition()
        viewX = viewPosition.getX()
        viewY = viewPosition.getY()
        self.animationInterface.paintThreedXYZ(graphics, viewX, viewY, 3)
    

    def getPickedUpLayerInterfaceFactoryInterface(self):
        return self.pickedUpLayerInterfaceFactoryInterface
    

    def setPickedUp(self):
        self.setDestroyed(True)
    

    def isDestroyed(self):
        return self.destroyed
    

    @java_hints(destroyed="bool")
    def setDestroyed(self, destroyed):
        from ab.org.allbinary.game.combat.destroy.DestroyedLayerProcessor import DestroyedLayerProcessor
        self.destroyed = destroyed
        if java_predicate(self, "isDestroyed"):
            DestroyedLayerProcessor.getInstance().add(self)
    

    @java_hints(damage="int", damageType="int")
    def damage(self, damage, damageType):
        pass
    

    @java_hints(damageType="int")
    def getDamage(self, damageType):
        return 0
    

    # throws Exception
    @java_hints(gl="GL")
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL import GL
        from ab.org.allbinary.image.opengles.OpenGLSurfaceChangedInterface import OpenGLSurfaceChangedInterface
        openGLSurfaceChangedInterface = self.animationInterface
        openGLSurfaceChangedInterface.set(gl)
# from javax.microedition.khronos.opengles.GL import GL
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.game.collision.CollidableAlwaysPickupNeverCollideBehaviorFactory import CollidableAlwaysPickupNeverCollideBehaviorFactory
# from org.allbinary.game.combat.destroy.DestroyedLayerProcessor import DestroyedLayerProcessor
# from org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
# from org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.image.opengles.OpenGLSurfaceChangedInterface import OpenGLSurfaceChangedInterface
# from org.allbinary.view.ViewPositionBase import ViewPositionBase
from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory


