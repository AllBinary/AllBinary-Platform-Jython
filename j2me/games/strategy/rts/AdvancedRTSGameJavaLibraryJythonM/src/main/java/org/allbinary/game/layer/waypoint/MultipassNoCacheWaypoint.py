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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.layer.building.event.BuildingEventListenerInterface import BuildingEventListenerInterface
from ab.org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase


@java_inherited_overloads
class MultipassNoCacheWaypoint(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(WaypointBase, BuildingEventListenerInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("ownerLayer", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "ownerLayer" not in vars(self): self.ownerLayer = None
    

    @java_hints(ownerLayer="PathFindingLayerInterface", sound="Sound")
    def __init__(self, ownerLayer, sound):
        MultipassNoCacheWaypoint._java_defaults(self)
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.media.audio.Sound import Sound
        super(MultipassNoCacheWaypoint, self).__init__(sound)
        MultipassNoCacheWaypoint._init_fields(self)
        self.ownerLayer = ownerLayer
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        java_super_call(super(MultipassNoCacheWaypoint, self), "setAllBinaryGameLayerManager", allBinaryGameLayerManager)
    

    def releaseCachedPaths(self):
        pass
    

    # throws Exception
    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def getPathFindingInfo(self, geographicMapCellPosition):
        from ab.org.allbinary.game.media.graphics.geography.map.racetrack.PathFindingInfoFactory import PathFindingInfoFactory
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.racetrack.CustomMapGenerator import CustomMapGenerator
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMap import RaceTrackGeographicMap
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        startGeographicMapCellPosition = geographicMapCellPosition
        endGeographicMapCellPosition = self.getEndGeographicMapCellPosition(startGeographicMapCellPosition)
        if endGeographicMapCellPosition is None:
            return PathFindingInfo.NULL_PATH_FINDING_INFO
        if startGeographicMapCellPosition is endGeographicMapCellPosition:
            if self.ownerLayer.shouldHandleStartSameAsEnd():
                return PathFindingInfo.NULL_PATH_FINDING_INFO
            else:
                raise Exception("Start should not be End: " + java_str(endGeographicMapCellPosition))
        geographicMapCompositeInterface = self.allBinaryGameLayerManagerP
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        raceTrackGeographicMap = geographicMapInterface
        raceTrackGeographicMapCellTypeFactory = raceTrackGeographicMap.getGeographicMapCellTypeFactory()
        customMapGenerator = raceTrackGeographicMap.getCustomMapGenerator()
        customMapGenerator.copyMapIntoCustomMap()
        customMapArray = customMapGenerator.getCustomMapArray()
        customMapArray[startGeographicMapCellPosition.getRow()].__setitem__(startGeographicMapCellPosition.getColumn(), raceTrackGeographicMapCellTypeFactory.getStartType())
        customMapArray[endGeographicMapCellPosition.getRow()].__setitem__(endGeographicMapCellPosition.getColumn(), raceTrackGeographicMapCellTypeFactory.getEndType())
        pathFindingInfo = PathFindingInfoFactory.getInstance().getInstancePathFindingInfo(raceTrackGeographicMap, customMapArray)
        return pathFindingInfo
    

    # throws Exception
    @java_hints(geographicMapCellPosition="GeographicMapCellPosition", pathFindingInfo="PathFindingInfo", multipassState="MultipassState")
    def getPathsList(self, geographicMapCellPosition, pathFindingInfo, multipassState):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.media.graphics.geography.pathfinding.MultipassState import MultipassState
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathGenerator import PathGenerator
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        try:
            if pathFindingInfo is None:
                self.logUtil.putF("pathFindingInfo: " + java_str(pathFindingInfo), self, "getPathsList")
                return BasicArrayListUtil.getInstance().getImmutableInstance()
            geographicMapCompositeInterface = self.allBinaryGameLayerManagerP
            geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
            list_ = PathGenerator.getInstance().createN(geographicMapInterface, pathFindingInfo, 2, multipassState)
            if list_ is not None and list_ is not BasicArrayListUtil.getInstance().getImmutableInstance():
                if list_.size() < 1:
                    raise Exception("Path may have been cleared by clearing caching")
                return list_
            return BasicArrayListUtil.getInstance().getImmutableInstance()
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "getPathsList", e)
            return BasicArrayListUtil.getInstance().getImmutableInstance()
    

    # throws Exception
    @java_hints(startGeographicMapCellPosition="GeographicMapCellPosition")
    def getEndGeographicMapCellPosition(self, startGeographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        endList = self.ownerLayer.getEndGeographicMapCellPositionList()
        endGeographicMapCellPosition = BasicArrayListUtil.getInstance().getRandom(endList)
        if startGeographicMapCellPosition is endGeographicMapCellPosition:
            for index in range((_jw if [_jw for _jw in (endList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                endGeographicMapCellPosition = endList.get(index)
                if startGeographicMapCellPosition is not endGeographicMapCellPosition:
                    break
        return endGeographicMapCellPosition
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    # throws Exception
    @java_hints(event="RTSLayerEvent")
    def onBuildingEvent(self, event):
        from ab.org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
        pass
    

    def reset(self):
        self.getConnectedWaypointList().clear()
    

    # throws Exception
    @java_hints(unitLayer="PathFindingLayerInterface")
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
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.RTSLayerEvent import RTSLayerEvent
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.game.layer.unit.UnitWaypointBehavior import UnitWaypointBehavior
# from org.allbinary.game.media.graphics.geography.map.racetrack.PathFindingInfoFactory import PathFindingInfoFactory
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.media.audio.Sound import Sound
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.media.graphics.geography.map.racetrack.CustomMapGenerator import CustomMapGenerator
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMap import RaceTrackGeographicMap
# from org.allbinary.media.graphics.geography.pathfinding.MultipassState import MultipassState
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
# from org.allbinary.media.graphics.geography.pathfinding.PathGenerator import PathGenerator
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


