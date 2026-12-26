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
# package org.allbinary.game.combat.weapon

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class SimpleWeaponProperties(object):

    def _init_fields(self):
        if "damage" not in vars(self): self.damage = 0
        if "dissipation" not in vars(self): self.dissipation = 0
        if "range" not in vars(self): self.range = 0

    def __init__(self):
        SimpleWeaponProperties._init_fields(self)
    

    @java_hints(simpleWeaponProperties="SimpleWeaponProperties")
    def set(self, simpleWeaponProperties):
        self.setDamage(simpleWeaponProperties.getDamage())
        self.setDissipation(simpleWeaponProperties.getDissipation())
        self.setRange(simpleWeaponProperties.getRange())
    

    @java_hints(damage="int")
    def setDamage(self, damage):
        self.damage = damage
    

    def getDamage(self):
        return self.damage
    

    @java_hints(dissipation="int")
    def setDissipation(self, dissipation):
        self.dissipation = dissipation
    

    def getDissipation(self):
        return self.dissipation
    

    def getRange(self):
        return self.range
    

    @java_hints(range="int")
    def setRange(self, range):
        self.range = range


