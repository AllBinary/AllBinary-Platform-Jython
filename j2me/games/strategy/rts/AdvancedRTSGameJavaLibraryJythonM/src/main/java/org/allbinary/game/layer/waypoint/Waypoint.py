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
# package org.allbinary.game.layer.waypoint

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.building.event.BuildingEventListenerInterface import BuildingEventListenerInterface
from ab.org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase


@java_inherited_overloads
class Waypoint(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(WaypointBase, BuildingEventListenerInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicArrayListUtil", None)
        vars(self).setdefault("ownerLayer", None)
        vars(self).setdefault("endList", None)
        vars(self).setdefault("paths", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.logUtil = LogUtil.getInstance()
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
        if "ownerLayer" not in vars(self): self.ownerLayer = None
        self.endList = self.basicArrayListUtil.getImmutableInstance()
        self.paths = self.basicArrayListUtil.NULL_ARRAY_OF_ARRAY
    

    def __init__(self, ownerLayer, sound):
        Waypoint._java_defaults(self)
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.media.audio.Sound import Sound
        super(Waypoint, self).__init__(sound)
        Waypoint._init_fields(self)
        self.ownerLayer = ownerLayer
    

    # throws Exception
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        java_super_call(super(Waypoint, self), "setAllBinaryGameLayerManager", allBinaryGameLayerManager)
        geographicMapCompositeInterface = allBinaryGameLayerManager
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        tiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        if self.paths != self.basicArrayListUtil.NULL_ARRAY_OF_ARRAY:
            raise RuntimeError()
        self.endList = self.ownerLayer.getEndGeographicMapCellPositionList()
        self.paths = [[None] * (tiledLayer.getRows()) for _ in range(tiledLayer.getColumns())]
        self.clearPaths()
    

    def releaseCachedPaths(self):
        from ab.org.allbinary.media.graphics.geography.pathfinding.BasicGeographicMapExtractedPathsCacheFactory import BasicGeographicMapExtractedPathsCacheFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        columnIndex = len(self.paths)
        while True:
            columnIndex = columnIndex - 1
            if not (columnIndex >= 0): break
            rowIndex = len(self.paths)
            while True:
                rowIndex = rowIndex - 1
                if not (rowIndex >= 0): break
                pathsList = self.paths[columnIndex][rowIndex]
                if pathsList != self.basicArrayListUtil.getImmutableInstance():
                    BasicGeographicMapExtractedPathsCacheFactory.getInstance().release(pathsList)
    

    # throws Exception
    def getPathsListFromCacheOnly(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.paths[geographicMapCellPosition.getColumn()][geographicMapCellPosition.getRow()]
    

    # throws Exception
    def getPathsListRunnable(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pathsList = self.paths[geographicMapCellPosition.getColumn()][geographicMapCellPosition.getRow()]
        if pathsList == self.basicArrayListUtil.getImmutableInstance():
            pathsList = self.createPaths(geographicMapCellPosition)
            self.paths[geographicMapCellPosition.getColumn()][geographicMapCellPosition.getRow()] = pathsList
        return pathsList
    

    def getEndGeographicMapCellPosition(self, startGeographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        endGeographicMapCellPosition = self.basicArrayListUtil.getRandom(self.endList)
        if startGeographicMapCellPosition == endGeographicMapCellPosition:
            for index in range(self.endList.size() - 1, 0 - 1, -1):
                endGeographicMapCellPosition = self.endList.get(index)
                if startGeographicMapCellPosition != endGeographicMapCellPosition:
                    break
        return endGeographicMapCellPosition
    

    # throws Exception
    def createPaths(self, startGeographicMapCellPosition):
        from ab.org.allbinary.game.media.graphics.geography.map.racetrack.PathFindingInfoFactory import PathFindingInfoFactory
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.racetrack.CustomMapGenerator import CustomMapGenerator
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMap import RaceTrackGeographicMap
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathGenerator import PathGenerator
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        if self.endList.size() == 0:
            return self.basicArrayListUtil.getImmutableInstance()
        endGeographicMapCellPosition = self.getEndGeographicMapCellPosition(startGeographicMapCellPosition)
        if endGeographicMapCellPosition is None:
            return self.basicArrayListUtil.getImmutableInstance()
        if startGeographicMapCellPosition == endGeographicMapCellPosition:
            if self.ownerLayer.shouldHandleStartSameAsEnd():
                return self.basicArrayListUtil.getImmutableInstance()
            else:
                raise Exception("Start should not be End: " + unicode(self.endList.size()))
        geographicMapCompositeInterface = self.allBinaryGameLayerManagerP
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        raceTrackGeographicMap = geographicMapInterface
        raceTrackGeographicMapCellTypeFactory = raceTrackGeographicMap.getGeographicMapCellTypeFactory()
        customMapGenerator = raceTrackGeographicMap.getCustomMapGenerator()
        customMapGenerator.copyMapIntoCustomMap()
        customMapArray = customMapGenerator.getCustomMapArray()
        customMapArray[startGeographicMapCellPosition.getRow()][startGeographicMapCellPosition.getColumn()] = raceTrackGeographicMapCellTypeFactory.getStartType()
        customMapArray[endGeographicMapCellPosition.getRow()][endGeographicMapCellPosition.getColumn()] = raceTrackGeographicMapCellTypeFactory.getEndType()
        pathFindingInfo = PathFindingInfoFactory.getInstance().getInstancePathFindingInfo(raceTrackGeographicMap, customMapArray)
        list_ = PathGenerator.getInstance().getInstanceNoCache(geographicMapInterface, pathFindingInfo, 2)
        if list_.size() < 1:
            raise Exception("Path may have been cleared by clearing caching")
        return list_
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    # throws Exception
    def onBuildingEvent(self, event):
        from ab.org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
        self.clearPaths()
    

    def clearPaths(self):
        columnIndex = len(self.paths)
        while True:
            columnIndex = columnIndex - 1
            if not (columnIndex >= 0): break
            rowIndex = len(self.paths)
            while True:
                rowIndex = rowIndex - 1
                if not (rowIndex >= 0): break
                self.paths[columnIndex][rowIndex] = self.basicArrayListUtil.getImmutableInstance()
    

    def reset(self):
        self.getConnectedWaypointList().clear()
        self.releaseCachedPaths()
    

    # throws Exception
    def visit(self, unitLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.game.layer.unit.UnitWaypointBehavior import UnitWaypointBehavior
        if unitLayer.getGroupInterface()[0] != self.ownerLayer.getGroupInterface()[0]:
            return
        size = self.getConnectedWaypointList().size()
        if size > 0:
            unitWaypointBehavior = unitLayer.getWaypointBehavior()
            while self.getConnectedWaypointList().size() > 0:
                rtsLayer = self.getConnectedWaypointList().get(0)
                if java_predicate(rtsLayer, "isDestroyed"):
                    self.getConnectedWaypointList().remove(rtsLayer)
                else:
                    unitLayer.handleCost(self.ownerLayer)
                    unitWaypointBehavior.insertWaypoint(0, rtsLayer)
                    break
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.game.layer.unit.UnitWaypointBehavior import UnitWaypointBehavior
# from org.allbinary.game.media.graphics.geography.map.racetrack.PathFindingInfoFactory import PathFindingInfoFactory
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.media.audio.Sound import Sound
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.media.graphics.geography.map.racetrack.CustomMapGenerator import CustomMapGenerator
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMap import RaceTrackGeographicMap
# from org.allbinary.media.graphics.geography.pathfinding.BasicGeographicMapExtractedPathsCacheFactory import BasicGeographicMapExtractedPathsCacheFactory
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
# from org.allbinary.media.graphics.geography.pathfinding.PathGenerator import PathGenerator
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


