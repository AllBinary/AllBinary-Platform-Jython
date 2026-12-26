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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.multiplayer.layer.MultiPlayerGameLayer import MultiPlayerGameLayer
from ab.org.allbinary.game.tick.TickableInterface import TickableInterface


@java_inherited_overloads
class WeaponLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(MultiPlayerGameLayer, TickableInterface))
    def _java_defaults(self):
        vars(self).setdefault("animationInterface", None)
        vars(self).setdefault("initAnimationInterface", None)
        vars(self).setdefault("destroyedAnimationInterface", None)
        vars(self).setdefault("sourceLayerInterface", None)
        vars(self).setdefault("totalDamage", 0)
        vars(self).setdefault("initDamage", 0)
        vars(self).setdefault("destroyed", False)
        vars(self).setdefault("scoreableInterface", None)
        vars(self).setdefault("movement", None)
        vars(self).setdefault("weaponProperties", None)
        vars(self).setdefault("multiPlayerType", 0)
        vars(self).setdefault("collidableWeaponBehavior", None)

    def _init_fields(self):
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.score.NoScoreable import NoScoreable
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.animationInterface = NullAnimationFactory.getFactoryInstance().getInstance(0)
        if "initAnimationInterface" not in vars(self): self.initAnimationInterface = None
        if "destroyedAnimationInterface" not in vars(self): self.destroyedAnimationInterface = None
        self.sourceLayerInterface = AllBinaryLayer.NULL_ALLBINARY_LAYER
        if "totalDamage" not in vars(self): self.totalDamage = 0
        if "initDamage" not in vars(self): self.initDamage = 0
        self.destroyed = True
        self.scoreableInterface = NoScoreable.getInstance()
        if "movement" not in vars(self): self.movement = None
        self.weaponProperties = WeaponProperties.NULL_WEAPON_PROPERTIES
        if "multiPlayerType" not in vars(self): self.multiPlayerType = 0
        self.collidableWeaponBehavior = CollidableWeaponBehavior.getNullInstance()
    

    @java_hints(name="str", remoteInfo="RemoteInfo", multiPlayerType="int", movement="Movement", animationInterface="Animation", destroyedAnimationInterface="Animation", rectangle="Rectangle", viewPosition="ViewPositionBase")
    def __init__(self, name, remoteInfo, multiPlayerType, movement, animationInterface, destroyedAnimationInterface, rectangle, viewPosition):
        WeaponLayer._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
        from ab.org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.physics.movement.Movement import Movement
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(WeaponLayer, self).__init__(remoteInfo, BasicGroupFactory.getInstance().NONE_ARRAY, name, rectangle, viewPosition)
        WeaponLayer._init_fields(self)
        self.initAnimationInterface = animationInterface
        self.setAnimationInterface(animationInterface)
        self.destroyedAnimationInterface = destroyedAnimationInterface
        self.movement = movement
        self.multiPlayerType = multiPlayerType
    

    @java_hints(collidableInferface="CollidableBaseBehavior")
    def setCollidableInferface(self, collidableInferface):
        from ab.org.allbinary.game.collision.CollidableBaseBehavior import CollidableBaseBehavior
        java_super_call(super(WeaponLayer, self), "setCollidableInferface", collidableInferface)
        self.collidableWeaponBehavior = self.getCollidableInferface()
    

    # throws Exception
    @java_hints(x="int", y="int", z="int")
    def initXYZ(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    

    # throws Exception
    @java_hints(sourceLayerInterface="AllBinaryLayer", angle="int", otherAngle="int", weaponProperties="WeaponProperties", scoreable="ScoreableInterface")
    def init(self, sourceLayerInterface, angle, otherAngle, weaponProperties, scoreable):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.setWeaponPropertiesP(weaponProperties)
        self.setReadyForExplosion(False)
        self.setAnimationInterface(self.getInitAnimationInterfaceP())
        self.setOwnerLayerInterface(sourceLayerInterface)
        self.collidableWeaponBehavior.init(sourceLayerInterface)
        self.setGroupInterfaces()
        if scoreable is not None:
            self.scoreableInterface = scoreable
        self.totalDamage = 0
        self.initDamage = weaponProperties.getDamage()
        self.setDestroyed(False)
        self.movement.init(weaponProperties.getSpeed(), angle, otherAngle)
    

    def setGroupInterfaces(self):
        from ab.org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
        basicGroupFactory = BasicGroupFactory.getInstance()
        if self.sourceLayerInterface.getGroupInterface()[0] == basicGroupFactory.ENEMY:
            self.setGroupInterface(basicGroupFactory.ENEMY_ARRAY)
        else:
            self.setGroupInterface(self.sourceLayerInterface.getGroupInterface())
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        if java_predicate(self, "isExhausted") and not (java_predicate(self, "isDestroyed")):
            if java_predicate(self, "isReadyForExplosion"):
                indexedAnimationInterface = self.getAnimationInterface()
                currentFrame = indexedAnimationInterface.getFrame()
                if currentFrame < indexedAnimationInterface.getAnimationSize() - 1:
                    indexedAnimationInterface.nextFrame()
                else:
                    self.setDestroyed(True)
            else:
                collidableWeaponBehavior = self.getCollidableInferface()
                if java_predicate(collidableWeaponBehavior, "isCollided"):
                    self.setAnimationInterface(self.destroyedAnimationInterface)
                    self.getMovement().stop()
                    self.setReadyForExplosion(True)
                else:
                    self.setDestroyed(True)
        self.movement.process(self)
        self.totalDamage += self.weaponProperties.getDissipation()
    

    def isDestroyed(self):
        return self.destroyed
    

    @java_hints(damage="int", damageType="int")
    def damage(self, damage, damageType):
        self.totalDamage = (_jw if [_jw for _jw in (self.totalDamage + damage * damage,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(total="int")
    def givePoints(self, total):
        from ab.org.allbinary.game.configuration.GameConfigurationUtil import GameConfigurationUtil
        self.scoreableInterface.addPoints(GameConfigurationUtil.getInstance().getCompetitionValue() * total)
    

    def isExhausted(self):
        if self.totalDamage > self.getInitDamage() or self.totalDamage < 0:
            return True
        else:
            return False
    

    @java_hints(damageType="int")
    def getDamage(self, damageType):
        if not (java_predicate(self, "isExhausted")):
            total = (_jw if [_jw for _jw in (self.getInitDamage() - self.totalDamage,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            self.givePoints(total)
            return total
        return 0
    

    @java_hints(destroyed="bool")
    def setDestroyed(self, destroyed):
        from ab.org.allbinary.game.combat.destroy.DestroyedLayerProcessor import DestroyedLayerProcessor
        from ab.org.allbinary.game.score.NoScoreable import NoScoreable
        self.destroyed = destroyed
        if java_predicate(self, "isDestroyed"):
            self.scoreableInterface = NoScoreable.getInstance()
            DestroyedLayerProcessor.getInstance().add(self)
    

    def getInitDamage(self):
        return self.initDamage
    

    @java_hints(animationInterface="Animation")
    def setAnimationInterface(self, animationInterface):
        from ab.org.allbinary.animation.Animation import Animation
        self.animationInterface = animationInterface
    

    def getAnimationInterface(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.animationInterface
    

    def getInitAnimationInterfaceP(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.initAnimationInterface
    

    @java_hints(initAnimationInterface="Animation")
    def setInitAnimationInterfaceP(self, initAnimationInterface):
        from ab.org.allbinary.animation.Animation import Animation
        self.initAnimationInterface = initAnimationInterface
    

    def getDestroyedAnimationInterface(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.destroyedAnimationInterface
    

    def getOwnerLayerInterface(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return self.sourceLayerInterface
    

    @java_hints(sourceLayerInterface="AllBinaryLayer")
    def setOwnerLayerInterface(self, sourceLayerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.sourceLayerInterface = sourceLayerInterface
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        viewPosition = self.getViewPosition()
        self.animationInterface.paintXY(graphics, viewPosition.getX() - self.getHalfWidth(), viewPosition.getY() - self.getHalfHeight())
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        viewPosition = self.getViewPosition()
        self.animationInterface.paintThreedXYZ(graphics, viewPosition.getX() - self.getHalfWidth(), viewPosition.getY() - self.getHalfHeight(), viewPosition.getZ() - self.getHalfDepth())
    

    def getMovement(self):
        from ab.org.allbinary.physics.movement.Movement import Movement
        return self.movement
    

    @java_hints(movement="Movement")
    def setMovement(self, movement):
        from ab.org.allbinary.physics.movement.Movement import Movement
        self.movement = movement
    

    def getType(self):
        return WeaponLayer.getStaticType()
    

    @staticmethod
    def getStaticType():
        return 0
    

    def getMultiPlayerType(self):
        return self.multiPlayerType
    

    @java_hints(weaponProperties="WeaponProperties")
    def setWeaponPropertiesP(self, weaponProperties):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        self.weaponProperties = weaponProperties
    

    def getWeaponPropertiesP(self):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        return self.weaponProperties
    

    def implmentsTickableInterface(self):
        return True
    

    # throws Exception
    @java_hints(gl="GL")
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL import GL
        self.initAnimationInterface.set(gl)
# from javax.microedition.khronos.opengles.GL import GL
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.IndexedAnimation import IndexedAnimation
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.game.collision.CollidableBaseBehavior import CollidableBaseBehavior
# from org.allbinary.game.combat.destroy.DestroyedLayerProcessor import DestroyedLayerProcessor
# from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
# from org.allbinary.game.configuration.GameConfigurationUtil import GameConfigurationUtil
# from org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
# from org.allbinary.game.multiplayer.layer.RemoteInfo import RemoteInfo
# from org.allbinary.game.score.NoScoreable import NoScoreable
# from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.physics.movement.Movement import Movement
# from org.allbinary.view.ViewPosition import ViewPosition
# from org.allbinary.view.ViewPositionBase import ViewPositionBase
from ab.org.allbinary.game.layer.weapon.CollidableWeaponBehavior import CollidableWeaponBehavior


