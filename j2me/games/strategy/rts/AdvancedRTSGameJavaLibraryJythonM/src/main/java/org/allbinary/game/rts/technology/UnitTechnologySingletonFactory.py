# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.rts.technology

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class UnitTechnologySingletonFactory(object):
    instance = None

    def _init_fields(self):
        if "damage" not in vars(self): self.damage = 0
        if "health" not in vars(self): self.health = 0
        if "reload" not in vars(self): self.reload = 0
        if "repair" not in vars(self): self.repair = 0
        if "speed" not in vars(self): self.speed = 0
    

    @staticmethod
    def getInstance():
        return UnitTechnologySingletonFactory.instance
    

    def __init__(self):
        UnitTechnologySingletonFactory._init_fields(self)
    

    def init(self):
        self.setDamage(0)
        self.setHealth(0)
        self.setReload(0)
        self.setRepair(0)
        self.setSpeed(0)
    

    def getDamage(self):
        return self.damage
    

    @java_hints(damage="int")
    def setDamage(self, damage):
        self.damage = damage
    

    def getHealth(self):
        return self.health
    

    @java_hints(health="int")
    def setHealth(self, health):
        self.health = health
    

    def getReload(self):
        return self.reload
    

    @java_hints(reload="int")
    def setReload(self, reload):
        self.reload = reload
    

    def getRepair(self):
        return self.repair
    

    @java_hints(repair="int")
    def setRepair(self, repair):
        self.repair = repair
    

    def getSpeed(self):
        return self.speed
    

    @java_hints(speed="int")
    def setSpeed(self, speed):
        self.speed = speed


def _UnitTechnologySingletonFactory_instance():
    return UnitTechnologySingletonFactory()

lazy_static(UnitTechnologySingletonFactory, "instance", _UnitTechnologySingletonFactory_instance)

