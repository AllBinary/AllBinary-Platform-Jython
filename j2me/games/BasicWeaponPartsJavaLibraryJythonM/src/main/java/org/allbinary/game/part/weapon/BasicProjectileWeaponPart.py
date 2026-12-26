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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart


@java_inherited_overloads
class BasicProjectileWeaponPart(BasicWeaponPart):
    def _java_defaults(self):
        vars(self).setdefault("weaponLayerCircularStaticPool", None)

    def _init_fields(self):
        if "weaponLayerCircularStaticPool" not in vars(self): self.weaponLayerCircularStaticPool = None
    

    @staticmethod
    @java_hints(animationInterface="Animation", weaponLayerCircularStaticPool="WeaponLayerCircularPool")
    def createBasicProjectileWeaponPart(animationInterface, weaponLayerCircularStaticPool):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
        from ab.org.allbinary.game.score.NoScoreable import NoScoreable
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return BasicProjectileWeaponPart(animationInterface, AllBinaryLayer.NULL_ALLBINARY_LAYER, weaponLayerCircularStaticPool, WeaponProperties.NULL_WEAPON_PROPERTIES, NoScoreable.getInstance(), RelativeRelationship.NULL_RELATIVE_RELATIONSHIP)
    

    @java_hints(animationInterface="Animation", sourceLayerInterface="AllBinaryLayer", weaponLayerCircularStaticPool="WeaponLayerCircularPool", weaponProperties="WeaponProperties", scoreableInterface="ScoreableInterface", relativeRelationship="RelativeRelationship")
    def __init__(self, animationInterface, sourceLayerInterface, weaponLayerCircularStaticPool, weaponProperties, scoreableInterface, relativeRelationship):
        BasicProjectileWeaponPart._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(BasicProjectileWeaponPart, self).__init__(animationInterface, sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship)
        BasicProjectileWeaponPart._init_fields(self)
        self.weaponLayerCircularStaticPool = weaponLayerCircularStaticPool
    

    # throws Exception
    @java_hints(allbinaryLayerManager="AllBinaryLayerManager", angle="int", otherAngle="int", weaponProperties="WeaponProperties", scoreableInterface="ScoreableInterface")
    def processScore(self, allbinaryLayerManager, angle, otherAngle, weaponProperties, scoreableInterface):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.layer.weapon.WeaponLayer import WeaponLayer
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        weaponLayer = self.weaponLayerCircularStaticPool.getInstanceWeaponLayer(self.getOwnerLayerInterface(), self.relativeRelationship.getX(), self.relativeRelationship.getY(), self.relativeRelationship.getZ(), angle, otherAngle, weaponProperties, scoreableInterface)
        allbinaryLayerManager.append(weaponLayer)
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
# from org.allbinary.game.layer.weapon.WeaponLayer import WeaponLayer
# from org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
# from org.allbinary.game.score.NoScoreable import NoScoreable
# from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
# from org.allbinary.graphics.RelativeRelationship import RelativeRelationship
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


