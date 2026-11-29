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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart


@java_inherited_overloads
class StraightMultiProjectileWeaponPart(BasicWeaponPart):
    def _java_defaults(self):
        vars(self).setdefault("weaponLayerCircularStaticPool", None)
        vars(self).setdefault("total", 0)
        vars(self).setdefault("noDecimalTrigTable", None)

    def _init_fields(self):
        from ab.org.allbinary.math.NoDecimalTrigTable import NoDecimalTrigTable
        if "weaponLayerCircularStaticPool" not in vars(self): self.weaponLayerCircularStaticPool = None
        if "total" not in vars(self): self.total = 0
        self.noDecimalTrigTable = NoDecimalTrigTable.getInstance()
    

    @staticmethod
    def createStraightMultiProjectileWeaponPart(animationInterface, weaponLayerCircularStaticPool):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
        from ab.org.allbinary.game.score.NoScoreable import NoScoreable
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return StraightMultiProjectileWeaponPart(animationInterface, AllBinaryLayer.NULL_ALLBINARY_LAYER, weaponLayerCircularStaticPool, 2, WeaponProperties.NULL_WEAPON_PROPERTIES, NoScoreable.getInstance(), RelativeRelationship.NULL_RELATIVE_RELATIONSHIP)
    

    def __init__(self, animationInterface, sourceLayerInterface, weaponLayerCircularStaticPool, total, weaponProperties, scoreableInterface, relativeRelationship):
        StraightMultiProjectileWeaponPart._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(StraightMultiProjectileWeaponPart, self).__init__(animationInterface, sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship)
        StraightMultiProjectileWeaponPart._init_fields(self)
        self.total = total
        self.weaponLayerCircularStaticPool = weaponLayerCircularStaticPool
    

    # throws Exception
    def processScore(self, allbinaryLayerManager, angle, otherAngle, weaponProperties, scoreableInterface):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.layer.weapon.WeaponLayer import WeaponLayer
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        sourceLayerInterface = self.getOwnerLayerInterface()
        reducedWidth = (java_divide(sourceLayerInterface.getWidth() * 8, 10))
        halfWidth = (int(reducedWidth) >> (int(1) & 31))
        x = self.relativeRelationship.getX()
        y = self.relativeRelationship.getY()
        sine = 0
        beamX = 0
        cosine = 0
        beamY = 0
        weaponLayer = None
        increment = int(reducedWidth / (self.total - 1))
        next = -halfWidth
        for index in range(0, self.total):
            sine = int((next * self.noDecimalTrigTable.sin(angle)))
            beamX = int((java_divide(sine, self.noDecimalTrigTable.SCALE)))
            cosine = int((next * self.noDecimalTrigTable.cos(angle)))
            beamY = -int((java_divide(cosine, self.noDecimalTrigTable.SCALE)))
            weaponLayer = self.weaponLayerCircularStaticPool.getInstanceWeaponLayer(sourceLayerInterface, x + beamX, y + beamY, 0, angle, otherAngle, weaponProperties, scoreableInterface)
            allbinaryLayerManager.append(weaponLayer)
            next += increment
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
# from org.allbinary.game.layer.weapon.WeaponLayer import WeaponLayer
# from org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
# from org.allbinary.game.score.NoScoreable import NoScoreable
# from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
# from org.allbinary.graphics.RelativeRelationship import RelativeRelationship
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.math.NoDecimalTrigTable import NoDecimalTrigTable


