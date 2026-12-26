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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ExplosionResources(object):
    instance = None

    def _init_fields(self):
        self.EXPLOSION_90_RESOURCE = "/explosion_sprite_90_by_90.png"
        self.EXPLOSION_60_RESOURCE = "/explosion_sprite_60_by_60.png"
        self.HALF_EXPLOSION_RESOURCE = "/explosion_sprite_30_by_30.png"
        self.THIRD_EXPLOSION_RESOURCE = "/explosion_sprite_15_by_15.png"
    

    @staticmethod
    def getInstance():
        return ExplosionResources.instance
    

    def __init__(self):
        ExplosionResources._init_fields(self)


def _ExplosionResources_instance():
    return ExplosionResources()

lazy_static(ExplosionResources, "instance", _ExplosionResources_instance)

