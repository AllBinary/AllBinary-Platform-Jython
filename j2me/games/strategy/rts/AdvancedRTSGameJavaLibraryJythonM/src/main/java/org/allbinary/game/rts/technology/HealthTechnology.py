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

from ab.org.allbinary.game.layer.RTSInterface import RTSInterface


class HealthTechnology(RTSInterface):

    def _init_fields(self):
        if "level" not in vars(self): self.level = 0
        if "maxLevel" not in vars(self): self.maxLevel = 0
    

    def __init__(self, maxLevel):
        HealthTechnology._init_fields(self)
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
        return (self.getLevel() * self.getLevel()) * 1000
    

    def isUpgradeable(self):
        if self.getLevel() < self.getMaxLevel():
            return True
        else:
            return False
    

    def upgrade(self):
        from ab.org.allbinary.game.rts.technology.UnitTechnologySingletonFactory import UnitTechnologySingletonFactory
        self.level += 1
        unitTechnologySingletonFactory = UnitTechnologySingletonFactory.getInstance()
        unitTechnologySingletonFactory.setHealth(unitTechnologySingletonFactory.getHealth() + (self.getLevel() * 100))
    

    def isSelfUpgradeable(self):
        return False


