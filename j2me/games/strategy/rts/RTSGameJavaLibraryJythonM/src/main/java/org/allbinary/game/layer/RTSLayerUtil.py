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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RTSLayerUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.identification.GroupCommonFactory import GroupCommonFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.groupCommonFactory = GroupCommonFactory.getInstance()
        self.MAX_RELOAD_TIME = java_ldiv(2147483647, 100000)

    def __init__(self):
        RTSLayerUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return RTSLayerUtil.instance
    

    @java_hints(weaponProperties="WeaponProperties", currentLevel="int", lastLevel="int")
    def createWeaponProperties(self, weaponProperties, currentLevel, lastLevel):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        reloadTime = weaponProperties.getReloadTime()
        if lastLevel > currentLevel:
            reloadTime = (_jw if [_jw for _jw in (reloadTime + 50,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        elif lastLevel < currentLevel:
            reloadTime = (_jw if [_jw for _jw in (reloadTime - 50,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        newWeaponProperties = WeaponProperties(reloadTime, weaponProperties.getTargetingTime(), weaponProperties.getSpeed().getUnscaled(), java_divide(weaponProperties.getDamage(), lastLevel) * currentLevel, weaponProperties.getDissipation())
        return newWeaponProperties
    

    @java_hints(rtsLayer="RTSLayer")
    def downgrade(self, rtsLayer):
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
        rtsLayer.setLevel(rtsLayer.getLevel() - 1)
        partInterfaceArray = rtsLayer.getPartInterfaceArray()
        size = len(partInterfaceArray)
        partInterface = None
        index = size
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            partInterface = partInterfaceArray[index]
            partInterface.setWeaponProperties(self.createWeaponProperties(partInterface.getWeaponProperties(), rtsLayer.getLevel(), rtsLayer.getLevel() + 1))
        rtsLayer.select()
    

    @java_hints(rtsLayer="RTSLayer")
    def upgrade(self, rtsLayer):
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
        rtsLayer.setLevel(rtsLayer.getLevel() + 1)
        partInterfaceArray = rtsLayer.getPartInterfaceArray()
        size = len(partInterfaceArray)
        partInterface = None
        index = size
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            partInterface = partInterfaceArray[index]
            partInterface.setWeaponProperties(self.createWeaponProperties(partInterface.getWeaponProperties(), rtsLayer.getLevel(), rtsLayer.getLevel() - 1))
        rtsLayer.select()
    

    @java_hints(cost="long")
    def getCostExponential(self, cost):
        return (java_ldiv(((_jw if [_jw for _jw in (cost * cost * cost,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)), ((_jw if [_jw for _jw in (cost * 1000,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000))))
    

    @java_hints(weaponProperties="WeaponProperties")
    def getWeaponPropertiesCost(self, weaponProperties):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        cost = (weaponProperties.getDamage() + weaponProperties.getRange() + ((java_divide(self.MAX_RELOAD_TIME, weaponProperties.getReloadTime())) >> 1))
        cost = self.getCostExponential(cost)
        return (_jw if [_jw for _jw in (cost,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(rtsLayer="RTSLayer")
    def getCost(self, rtsLayer):
        from ab.org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        from ab.org.allbinary.game.part.PartInterface import PartInterface
        from ab.org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart
        total = 0
        partInterfaceArray = rtsLayer.getPartInterfaceArray()
        size = len(partInterfaceArray)
        partInterface = None
        weaponProperties = None
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            partInterface = partInterfaceArray[index]
            weaponProperties = partInterface.getWeaponProperties()
            total = (_jw if [_jw for _jw in (total + self.getWeaponPropertiesCost(weaponProperties),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        return total
    

    @java_hints(rtsLayer="RTSLayer")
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
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            partInterface = partInterfaceArray[index]
            weaponProperties = partInterface.getWeaponProperties()
            downgradeWeaponCost = self.getWeaponPropertiesCost(self.createWeaponProperties(weaponProperties, rtsLayer.getLevel() - 1, rtsLayer.getLevel()))
            currentWeaponCost = self.getWeaponPropertiesCost(weaponProperties)
            downgradeCost = (_jw if [_jw for _jw in (downgradeCost + (currentWeaponCost - downgradeWeaponCost),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        downgradeCost = java_idiv((_jw if [_jw for _jw in (downgradeCost * 9,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 10)
        self.logUtil.putF(unicode(StringMaker().append("Total Cost: ").appendint(downgradeCost)), self, "getDowngradeCost")
        return downgradeCost
    

    @java_hints(rtsLayer="RTSLayer")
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
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            partInterface = partInterfaceArray[index]
            weaponProperties = partInterface.getWeaponProperties()
            upgradedWeaponCost = self.getWeaponPropertiesCost(self.createWeaponProperties(weaponProperties, rtsLayer.getLevel() + 1, rtsLayer.getLevel()))
            currentWeaponCost = self.getWeaponPropertiesCost(weaponProperties)
            upgradeCost = (_jw if [_jw for _jw in (upgradeCost + (upgradedWeaponCost - currentWeaponCost),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.logUtil.putF(unicode(StringMaker().append("Total Cost: ").appendint(upgradeCost)), self, "getUpgradeCost")
        return upgradeCost
    

    # throws Exception
    @java_hints(list_="BasicArrayList")
    def destroyAndClear(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        rtsLayer = None
        for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            rtsLayer = list_.get(index)
            rtsLayer.setDestroyed(True)
        list_.clear()
    

    @java_hints(baseRaceTrackGeographicMap="BaseRaceTrackGeographicMap")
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

