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
# package org.allbinary.game.combat.damage

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.combat.damage.DamageableInterface import DamageableInterface


class DamageableBaseBehavior(DamageableInterface):
    instance = None
    

    @staticmethod
    def getInstance():
        return DamageableBaseBehavior.instance
    

    def getName(self):
        return __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self))
    

    # throws Exception
    @java_hints(damage="int", damageType="int")
    def damage(self, damage, damageType):
        pass
    

    # throws Exception
    @java_hints(damageType="int")
    def getDamage(self, damageType):
        return 6000


def _DamageableBaseBehavior_instance():
    return DamageableBaseBehavior()

lazy_static(DamageableBaseBehavior, "instance", _DamageableBaseBehavior_instance)

