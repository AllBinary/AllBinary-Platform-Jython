# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface


class NullPathFindingLayer(PathFindingLayerInterface):
    NULL_PATH_FINDING_LAYER = None
    

    def getName(self):
        raise RuntimeError()
    

    # throws Exception
    def getEndGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    def shouldHandleStartSameAsEnd(self):
        raise RuntimeError()
    

    def getGeographicMapCellPositionArea(self):
        raise RuntimeError()
    

    def getHudPaintable(self):
        raise RuntimeError()
    

    # throws Exception
    @java_hints(ownerLayer="PathFindingLayerInterface")
    def handleCost(self, ownerLayer):
        raise RuntimeError()
    

    def getParentLayer(self):
        raise RuntimeError()
    

    def getRTSLayer2LogHelper(self):
        raise RuntimeError()
    

    # throws Exception
    @java_hints(targetGameLayer="PathFindingLayerInterface")
    def setTarget(self, targetGameLayer):
        raise RuntimeError()
    

    # throws Exception
    @java_hints(geographicMapCellHistory="GeographicMapCellHistory", geographicMapCellPositionBasicArrayList="BasicArrayList")
    def init(self, geographicMapCellHistory, geographicMapCellPositionBasicArrayList):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def getMoveOutOfBuildAreaPath(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    # throws Exception
    @java_hints(pathsList="BasicArrayList")
    def setClosestGeographicMapCellHistory(self, pathsList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def teleportTo(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    # throws Exception
    @java_hints(resource="int")
    def setLoad(self, resource):
        raise RuntimeError()
    

    # throws Exception
    def getSurroundingGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    def isSelected(self):
        raise RuntimeError()
    

    def shouldAddWaypointFromBuilding(self):
        raise RuntimeError()
    

    def isShowMoreCaptionStates(self):
        raise RuntimeError()
    

    # throws Exception
    @java_hints(reason="str")
    def trackTo(self, reason):
        raise RuntimeError()
    

    # throws Exception
    @java_hints(dx="int", dy="int")
    def trackToDXY(self, dx, dy):
        raise RuntimeError()
    

    # throws Exception
    @java_hints(allbinaryLayer="AllBinaryLayer", cellPosition="GeographicMapCellPosition")
    def buildingChase(self, allbinaryLayer, cellPosition):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    def getTrackingEvent(self):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        raise RuntimeError()
    

    def allStop(self):
        raise RuntimeError()
    

    def isWaypointListEmptyOrOnlyTargets(self):
        raise RuntimeError()
    

    # throws Exception
    def getCurrentGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    # throws Exception
    def getTopLeftGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    def getCaptionAnimationHelper(self):
        from ab.org.allbinary.animation.caption.CaptionAnimationHelperBase import CaptionAnimationHelperBase
        raise RuntimeError()
    

    def getWaypointBehavior(self):
        raise RuntimeError()
    

    def getWaypointLogHelper(self):
        from ab.org.allbinary.game.layer.waypoint.WaypointLogHelper import WaypointLogHelper
        raise RuntimeError()
    

    def getWaypoint2LogHelper(self):
        from ab.org.allbinary.game.layer.waypoint.Waypoint2LogHelper import Waypoint2LogHelper
        raise RuntimeError()
    

    def getWaypointRunnableLogHelper(self):
        from ab.org.allbinary.game.layer.waypoint.WaypointRunnableLogHelper import WaypointRunnableLogHelper
        raise RuntimeError()
    

    def getGroupInterface(self):
        from ab.org.allbinary.game.identification.Group import Group
        raise RuntimeError()
    

    # throws Exception
    def isDestroyed(self):
        raise RuntimeError()
    

    def getSourceId(self):
        raise RuntimeError()
# from org.allbinary.animation.caption.CaptionAnimationHelperBase import CaptionAnimationHelperBase
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.layer.waypoint.Waypoint2LogHelper import Waypoint2LogHelper
# from org.allbinary.game.layer.waypoint.WaypointLogHelper import WaypointLogHelper
# from org.allbinary.game.layer.waypoint.WaypointRunnableLogHelper import WaypointRunnableLogHelper
# from org.allbinary.game.tracking.TrackingEvent import TrackingEvent
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _NullPathFindingLayer_NULL_PATH_FINDING_LAYER():
    return NullPathFindingLayer()

lazy_static(NullPathFindingLayer, "NULL_PATH_FINDING_LAYER", _NullPathFindingLayer_NULL_PATH_FINDING_LAYER)

