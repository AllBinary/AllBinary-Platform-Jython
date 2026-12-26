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
# package org.allbinary.game.part.weapon

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.part.PartInterface import PartInterface
from ab.org.allbinary.game.part.weapon.SalvoInterface import SalvoInterface


class BasicWeaponPart(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(PartInterface, SalvoInterface))
    NULL_BASIC_WEAPON_PART = None

    def _init_fields(self):
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.score.NoScoreable import NoScoreable
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.animationInterface = NullAnimationFactory.getFactoryInstance().getInstance(0)
        self.ownerLayerInterface = AllBinaryLayer.NULL_ALLBINARY_LAYER
        self.weaponProperties = WeaponProperties.NULL_WEAPON_PROPERTIES
        self.scoreableInterface = NoScoreable.getInstance()
        self.relativeRelationship = RelativeRelationship.NULL_RELATIVE_RELATIONSHIP
    

    @staticmethod
    @java_hints(animationInterface="Animation")
    def createBasicWeaponPart(animationInterface):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.score.NoScoreable import NoScoreable
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return BasicWeaponPart(animationInterface, AllBinaryLayer.NULL_ALLBINARY_LAYER, WeaponProperties.NULL_WEAPON_PROPERTIES, NoScoreable.getInstance(), RelativeRelationship.NULL_RELATIVE_RELATIONSHIP)
    

    @java_hints(animationInterface="Animation", sourceLayerInterface="AllBinaryLayer", weaponProperties="WeaponProperties", scoreableInterface="ScoreableInterface", relativeRelationship="RelativeRelationship")
    def __init__(self, animationInterface, sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        BasicWeaponPart._init_fields(self)
        self.init(sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship)
        self.setAnimationInterface(animationInterface)
    

    @java_hints(sourceLayerInterface="AllBinaryLayer", weaponProperties="WeaponProperties", scoreableInterface="ScoreableInterface", relativeRelationship="RelativeRelationship")
    def init(self, sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.setOwnerLayerInterface(sourceLayerInterface)
        self.setWeaponProperties(weaponProperties)
        self.scoreableInterface = scoreableInterface
        self.relativeRelationship = relativeRelationship
    

    # throws Exception
    @java_hints(allbinaryLayerManager="AllBinaryLayerManager", angle="int", otherAngle="int")
    def process(self, allbinaryLayerManager, angle, otherAngle):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        self.processScore(allbinaryLayerManager, angle, otherAngle, self.getWeaponProperties(), self.scoreableInterface)
    

    # throws Exception
    @java_hints(allbinaryLayerManager="AllBinaryLayerManager", angle="int", otherAngle="int", weaponProperties="WeaponProperties", scoreableInterface="ScoreableInterface")
    def processScore(self, allbinaryLayerManager, angle, otherAngle, weaponProperties, scoreableInterface):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        raise Exception(CommonStrings.getInstance().NOT_IMPLEMENTED)
    

    def getOwnerLayerInterface(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return self.ownerLayerInterface
    

    @java_hints(ownerLayerInterface="AllBinaryLayer")
    def setOwnerLayerInterface(self, ownerLayerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.ownerLayerInterface = ownerLayerInterface
    

    def getAnimationInterface(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.animationInterface
    

    @java_hints(animationInterface="Animation")
    def setAnimationInterface(self, animationInterface):
        from ab.org.allbinary.animation.Animation import Animation
        self.animationInterface = animationInterface
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        viewPosition = self.getOwnerLayerInterface().getViewPosition()
        viewX = viewPosition.getX()
        viewY = viewPosition.getY()
        self.animationInterface.paintXY(graphics, viewX, viewY)
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def getWeaponProperties(self):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        return self.weaponProperties
    

    @java_hints(weaponProperties="WeaponProperties")
    def setWeaponProperties(self, weaponProperties):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        self.weaponProperties = weaponProperties
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
# from org.allbinary.game.score.NoScoreable import NoScoreable
# from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
# from org.allbinary.graphics.RelativeRelationship import RelativeRelationship
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.view.ViewPositionBase import ViewPositionBase


def _BasicWeaponPart_NULL_BASIC_WEAPON_PART():
    from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
    return BasicWeaponPart.createBasicWeaponPart(NullAnimationFactory.getFactoryInstance().getInstance(0))

lazy_static(BasicWeaponPart, "NULL_BASIC_WEAPON_PART", _BasicWeaponPart_NULL_BASIC_WEAPON_PART)

