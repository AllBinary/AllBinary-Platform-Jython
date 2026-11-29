# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RTSLayerUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.identification.GroupCommonFactory import GroupCommonFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.groupCommonFactory = GroupCommonFactory.getInstance()
        self.MAX_RELOAD_TIME = int(int(2147483647) / 100000)

    def __init__(self):
        RTSLayerUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return RTSLayerUtil.instance
    

    def createWeaponProperties(self, weaponProperties, currentLevel, lastLevel):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        reloadTime = weaponProperties.getReloadTime()
        if lastLevel > currentLevel:
            reloadTime = reloadTime + 50
        elif lastLevel < currentLevel:
            reloadTime = reloadTime - 50
        newWeaponProperties = WeaponProperties(reloadTime, weaponProperties.getTargetingTime(), weaponProperties.getSpeed().getUnscaled(), java_divide(weaponProperties.getDamage(), lastLevel) * currentLevel, weaponProperties.getDissipation())
        return newWeaponProperties
    

    def downgrade(self, rtsLayer):
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
        rtsLayer.setLevel(rtsLayer.getLevel() - 1)
        partInterfaceArray = rtsLayer.getPartInterfaceArray()
        size = len(partInterfaceArray)
        partInterface = None
        index = size
        while True:
            index = index - 1
            if not (index >= 0): break
            partInterface = partInterfaceArray[index]
            partInterface.setWeaponProperties(self.createWeaponProperties(partInterface.getWeaponProperties(), rtsLayer.getLevel(), rtsLayer.getLevel() + 1))
        rtsLayer.select()
    

    def upgrade(self, rtsLayer):
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
        rtsLayer.setLevel(rtsLayer.getLevel() + 1)
        partInterfaceArray = rtsLayer.getPartInterfaceArray()
        size = len(partInterfaceArray)
        partInterface = None
        index = size
        while True:
            index = index - 1
            if not (index >= 0): break
            partInterface = partInterfaceArray[index]
            partInterface.setWeaponProperties(self.createWeaponProperties(partInterface.getWeaponProperties(), rtsLayer.getLevel(), rtsLayer.getLevel() - 1))
        rtsLayer.select()
    

    def getCostExponential(self, cost):
        return (int((cost * cost * cost) / (cost * 1000)))
    

    def getWeaponPropertiesCost(self, weaponProperties):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        cost = (weaponProperties.getDamage() + weaponProperties.getRange() + ((java_divide(self.MAX_RELOAD_TIME, weaponProperties.getReloadTime())) >> 1))
        cost = self.getCostExponential(cost)
        return cost
    

    def getCost(self, rtsLayer):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
        total = 0
        partInterfaceArray = rtsLayer.getPartInterfaceArray()
        size = len(partInterfaceArray)
        partInterface = None
        weaponProperties = None
        for index in range(size - 1, 0 - 1, -1):
            partInterface = partInterfaceArray[index]
            weaponProperties = partInterface.getWeaponProperties()
            total += self.getWeaponPropertiesCost(weaponProperties)
        return total
    

    def getDowngradeCost(self, rtsLayer):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        partInterfaceArray = rtsLayer.getPartInterfaceArray()
        size = len(partInterfaceArray)
        downgradeCost = 0
        partInterface = None
        weaponProperties = None
        downgradeWeaponCost = 0
        currentWeaponCost = 0
        for index in range(size - 1, 0 - 1, -1):
            partInterface = partInterfaceArray[index]
            weaponProperties = partInterface.getWeaponProperties()
            downgradeWeaponCost = self.getWeaponPropertiesCost(self.createWeaponProperties(weaponProperties, rtsLayer.getLevel() - 1, rtsLayer.getLevel()))
            currentWeaponCost = self.getWeaponPropertiesCost(weaponProperties)
            downgradeCost += (currentWeaponCost - downgradeWeaponCost)
        downgradeCost = int(downgradeCost * 9 / 10)
        self.logUtil.putF(unicode(StringMaker().append("Total Cost: ").appendint(downgradeCost)), self, "getDowngradeCost")
        return downgradeCost
    

    def getUpgradeCost(self, rtsLayer):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        upgradeCost = 0
        partInterfaceArray = rtsLayer.getPartInterfaceArray()
        size = len(partInterfaceArray)
        partInterface = None
        weaponProperties = None
        upgradedWeaponCost = 0
        currentWeaponCost = 0
        for index in range(size - 1, 0 - 1, -1):
            partInterface = partInterfaceArray[index]
            weaponProperties = partInterface.getWeaponProperties()
            upgradedWeaponCost = self.getWeaponPropertiesCost(self.createWeaponProperties(weaponProperties, rtsLayer.getLevel() + 1, rtsLayer.getLevel()))
            currentWeaponCost = self.getWeaponPropertiesCost(weaponProperties)
            upgradeCost += (upgradedWeaponCost - currentWeaponCost)
        self.logUtil.putF(unicode(StringMaker().append("Total Cost: ").appendint(upgradeCost)), self, "getUpgradeCost")
        return upgradeCost
    

    # throws Exception
    def destroyAndClear(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        rtsLayer = None
        for index in range(list_.size() - 1, 0 - 1, -1):
            rtsLayer = list_.get(index)
            rtsLayer.setDestroyed(True)
        list_.clear()
    

    def createFakeRTSLayerHashtable(self, baseRaceTrackGeographicMap):
        from ab.org.allbinary.game.layer.FakeLayerManager import FakeLayerManager
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.racetrack.BaseRaceTrackGeographicMap import BaseRaceTrackGeographicMap
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        hashtable = StdUtil.getInstance().createHashtable()
        layerManager = FakeLayerManager(GameInfo.NONE)
        layerManager.setGeographicMapInterface([baseRaceTrackGeographicMap])
        hashtable.put(AllBinaryGameLayerManager.ID, layerManager)
        hashtable.put(DirectionFactory.getInstance().NAME, DirectionFactory.getInstance().LEFT)
        hashtable.put(self.groupCommonFactory.ID, BasicGroupFactory.getInstance().NONE_ARRAY)
        return hashtable
# from org.allbinary.game.identification.GroupCommonFactory import GroupCommonFactory
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.direction.DirectionFactory import DirectionFactory
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
# from org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
# from org.allbinary.game.part.PartInterface import PartInterface
# from org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.racetrack.BaseRaceTrackGeographicMap import BaseRaceTrackGeographicMap
# from org.allbinary.util.ABHashtable import ABHashtable


def _RTSLayerUtil_instance():
    return RTSLayerUtil()

lazy_static(RTSLayerUtil, "instance", _RTSLayerUtil_instance)

