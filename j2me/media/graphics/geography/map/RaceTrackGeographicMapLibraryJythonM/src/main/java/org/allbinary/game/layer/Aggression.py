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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class Aggression(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        self.ram = SmallIntegerSingletonFactory.getInstance().getAt(0)
        self.projectile = SmallIntegerSingletonFactory.getInstance().getAt(0)
        self.drops = SmallIntegerSingletonFactory.getInstance().getAt(0)
    

    @java_hints(ram="int", projectile="int", drops="int")
    def __init__(self, ram, projectile, drops):
        Aggression._init_fields(self)
        self.setRam(ram)
        self.setProjectile(projectile)
        self.setDrops(drops)
    

    def getRam(self):
        return self.ram
    

    @java_hints(ram="int")
    def setRam(self, ram):
        self.ram = ram
    

    def getProjectile(self):
        return self.projectile
    

    @java_hints(projectile="int")
    def setProjectile(self, projectile):
        self.projectile = projectile
    

    def getDrops(self):
        return self.drops
    

    @java_hints(drops="int")
    def setDrops(self, drops):
        self.drops = drops
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory


