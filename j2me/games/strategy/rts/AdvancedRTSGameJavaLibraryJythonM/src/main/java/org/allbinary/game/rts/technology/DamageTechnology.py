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
from ab.org.allbinary.game.layer.RTSInterface import RTSInterface


class DamageTechnology(RTSInterface):

    def _init_fields(self):
        if "level" not in vars(self): self.level = 0
        if "maxLevel" not in vars(self): self.maxLevel = 0
    

    @java_hints(maxLevel="int")
    def __init__(self, maxLevel):
        DamageTechnology._init_fields(self)
        self.maxLevel = maxLevel
    

    def isCompleted(self):
        return False
    

    def getPercentComplete(self):
        return 0
    

    def getLevel(self):
        return self.level
    

    def getMaxLevel(self):
        return self.maxLevel
    

    def getCost(self):
        return 0
    

    def downgrade(self):
        pass
    

    def getDowngradeCost(self):
        return 0
    

    def isDowngradeable(self):
        return False
    

    def getUpgradeCost(self):
        return (_jw if [_jw for _jw in ((self.getLevel() * self.getLevel()) * 1000,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def isUpgradeable(self):
        if self.getLevel() < self.getMaxLevel():
            return True
        else:
            return False
    

    def upgrade(self):
        from ab.org.allbinary.game.rts.technology.UnitTechnologySingletonFactory import UnitTechnologySingletonFactory
        self.level = self.level + 1 if self.level != 2147483647 else -2147483648
        unitTechnologySingletonFactory = UnitTechnologySingletonFactory.getInstance()
        unitTechnologySingletonFactory.setDamage(unitTechnologySingletonFactory.getDamage() + ((_jw if [_jw for _jw in (self.getLevel() * 100,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
    

    def isSelfUpgradeable(self):
        return False


