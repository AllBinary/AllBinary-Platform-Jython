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
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicWeaponPartCircularPool(object):
    NULL_BASIC_WEAPON_PART_CIRCULAR_POOL = None
    _lock = threading.RLock()

    def _init_fields(self):
        self.basicWeaponPart = BasicWeaponPart.NULL_BASIC_WEAPON_PART

    def __init__(self):
        BasicWeaponPartCircularPool._init_fields(self)
    

    # throws Exception
    @java_hints(basicWeaponPartFactoryInterface="BasicWeaponPartFactoryInterface")
    def init(self, basicWeaponPartFactoryInterface):
        self.basicWeaponPart = basicWeaponPartFactoryInterface.getInstance()
    

    # throws Exception
    @java_hints(sourceLayerInterface="AllBinaryLayer", weaponProperties="WeaponProperties", scoreableInterface="ScoreableInterface", relativeRelationship="RelativeRelationship")
    def getInstance(self, sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship):
        with self._lock:
            return BasicWeaponPartCircularPool.__dict__["_getInstance_unlocked"].__get__(self, BasicWeaponPartCircularPool)(sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship)

    @java_hints(sourceLayerInterface="AllBinaryLayer", weaponProperties="WeaponProperties", scoreableInterface="ScoreableInterface", relativeRelationship="RelativeRelationship")
    def _getInstance_unlocked(self, sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.basicWeaponPart.init(sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship)
        return self.basicWeaponPart
# from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
# from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
# from org.allbinary.graphics.RelativeRelationship import RelativeRelationship
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart


def _BasicWeaponPartCircularPool_NULL_BASIC_WEAPON_PART_CIRCULAR_POOL():
    return BasicWeaponPartCircularPool()

lazy_static(BasicWeaponPartCircularPool, "NULL_BASIC_WEAPON_PART_CIRCULAR_POOL", _BasicWeaponPartCircularPool_NULL_BASIC_WEAPON_PART_CIRCULAR_POOL)

