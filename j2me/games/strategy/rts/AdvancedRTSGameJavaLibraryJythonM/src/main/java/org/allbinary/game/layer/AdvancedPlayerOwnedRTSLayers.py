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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.layer.PlayerOwnedRTSLayers import PlayerOwnedRTSLayers


@java_inherited_overloads
class AdvancedPlayerOwnedRTSLayers(PlayerOwnedRTSLayers):
    def _java_defaults(self):
        vars(self).setdefault("unitsList", None)
        vars(self).setdefault("waypointsList", None)
        vars(self).setdefault("buildingList", None)
        vars(self).setdefault("baseList", None)
        vars(self).setdefault("garrisonList", None)
        vars(self).setdefault("houseList", None)
        vars(self).setdefault("labList", None)
        vars(self).setdefault("factoryList", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.unitsList = BasicArrayListD()
        self.waypointsList = BasicArrayListD()
        self.buildingList = BasicArrayListD()
        self.baseList = BasicArrayListD()
        self.garrisonList = BasicArrayListD()
        self.houseList = BasicArrayListD()
        self.labList = BasicArrayListD()
        self.factoryList = BasicArrayListD()

    def __init__(self):
        AdvancedPlayerOwnedRTSLayers._java_defaults(self)
        super(AdvancedPlayerOwnedRTSLayers, self).__init__()
        AdvancedPlayerOwnedRTSLayers._init_fields(self)
    

    def addUnit(self, rtsLayer):
        self.unitsList.add(rtsLayer)
        self.rtsLayerList.add(rtsLayer)
    

    def addWaypoint(self, rtsLayer):
        self.waypointsList.add(rtsLayer)
        self.rtsLayerList.add(rtsLayer)
    

    def addBase(self, rtsLayer):
        self.baseList.add(rtsLayer)
        self.buildingList.add(rtsLayer)
        self.rtsLayerList.add(rtsLayer)
    

    def addGarrison(self, rtsLayer):
        self.garrisonList.add(rtsLayer)
        self.buildingList.add(rtsLayer)
        self.rtsLayerList.add(rtsLayer)
    

    def addHouse(self, rtsLayer):
        self.houseList.add(rtsLayer)
        self.buildingList.add(rtsLayer)
        self.rtsLayerList.add(rtsLayer)
    

    def addLab(self, rtsLayer):
        self.labList.add(rtsLayer)
        self.buildingList.add(rtsLayer)
        self.rtsLayerList.add(rtsLayer)
    

    def addFactory(self, rtsLayer):
        self.factoryList.add(rtsLayer)
        self.buildingList.add(rtsLayer)
        self.rtsLayerList.add(rtsLayer)
    

    def removeUnit(self, gameLayer):
        self.unitsList.remove(gameLayer)
        self.rtsLayerList.remove(gameLayer)
    

    def removeWaypoint(self, gameLayer):
        self.waypointsList.remove(gameLayer)
        self.rtsLayerList.remove(gameLayer)
    

    def getUnitsList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.unitsList
    

    def getWaypointsList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.waypointsList
    

    def getBaseList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.baseList
    

    def getGarrisonList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.garrisonList
    

    def getHouseList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.houseList
    

    def getLabList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.labList
    

    def getFactoryList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.factoryList
    

    def getTotalBuildings(self):
        return self.baseList.size() + self.garrisonList.size() + self.houseList.size() + self.labList.size() + self.factoryList.size()
    

    def removeBuilding(self, layerInterface):
        self.buildingList.add(layerInterface)
        if self.getBaseList().remove(layerInterface):
            self.rtsLayerList.remove(layerInterface)
        elif self.getFactoryList().remove(layerInterface):
            self.rtsLayerList.remove(layerInterface)
        elif self.getGarrisonList().remove(layerInterface):
            self.rtsLayerList.remove(layerInterface)
        elif self.getLabList().remove(layerInterface):
            self.rtsLayerList.remove(layerInterface)
        elif self.getHouseList().remove(layerInterface):
            self.rtsLayerList.remove(layerInterface)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(java_super_call(super(AdvancedPlayerOwnedRTSLayers, self), "toString"))
        stringBuffer.append(" Bases: ")
        stringBuffer.appendint(self.getBaseList().size())
        stringBuffer.append(" Factory: ")
        stringBuffer.appendint(self.getFactoryList().size())
        stringBuffer.append(" Garrison: ")
        stringBuffer.appendint(self.getGarrisonList().size())
        stringBuffer.append(" Labs: ")
        stringBuffer.appendint(self.getLabList().size())
        stringBuffer.append(" Houses: ")
        stringBuffer.appendint(self.getHouseList().size())
        stringBuffer.append(" Waypoints: ")
        stringBuffer.appendint(self.getWaypointsList().size())
        stringBuffer.append(" Units: ")
        stringBuffer.appendint(self.getUnitsList().size())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def getBuildingList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.buildingList
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


