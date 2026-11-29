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
class ArcedMultiBeamWeaponPart(BasicWeaponPart):
    def _java_defaults(self):
        vars(self).setdefault("weaponLayerCircularStaticPool", None)
        vars(self).setdefault("total", 0)
        vars(self).setdefault("TOTAL_ANGLE", 0)

    def _init_fields(self):
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        if "weaponLayerCircularStaticPool" not in vars(self): self.weaponLayerCircularStaticPool = None
        if "total" not in vars(self): self.total = 0
        self.TOTAL_ANGLE = int(AngleFactory.getInstance().TOTAL_ANGLE)
    

    def __init__(self, animationInterface, sourceLayerInterface, weaponLayerCircularStaticPool, total, weaponProperties, scoreableInterface, relativeRelationship):
        ArcedMultiBeamWeaponPart._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(ArcedMultiBeamWeaponPart, self).__init__(animationInterface, sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship)
        ArcedMultiBeamWeaponPart._init_fields(self)
        self.total = total
        self.weaponLayerCircularStaticPool = weaponLayerCircularStaticPool
    

    # throws Exception
    def processScore(self, allbinaryLayerManager, angle, otherAngle, weaponProperties, scoreableInterface):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.layer.weapon.WeaponLayer import WeaponLayer
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        increment = ((int((int((self.total - 1) / self.TOTAL_ANGLE))) + 32768) % 65536 - 32768)
        minAngle = ((int((angle - (int((increment * self.total)) >> (int(1) & 31)))) + 32768) % 65536 - 32768)
        next = 0
        weaponLayer = None
        for index in range(0, self.total):
            weaponLayer = self.weaponLayerCircularStaticPool.getInstanceWeaponLayer(self.getOwnerLayerInterface(), self.relativeRelationship.getX(), self.relativeRelationship.getY(), 0, (minAngle + increment), otherAngle, weaponProperties, scoreableInterface)
            allbinaryLayerManager.append(weaponLayer)
            next += increment
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
# from org.allbinary.game.layer.weapon.WeaponLayer import WeaponLayer
# from org.allbinary.game.layer.weapon.WeaponLayerCircularPool import WeaponLayerCircularPool
# from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
# from org.allbinary.graphics.RelativeRelationship import RelativeRelationship
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.math.AngleFactory import AngleFactory


