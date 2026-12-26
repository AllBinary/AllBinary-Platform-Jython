# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class WaypointLayerInterface(object):
    

    # throws Exception
    @java_hints(geographicMapCellHistory="GeographicMapCellHistory", geographicMapCellPositionBasicArrayList="BasicArrayList")
    def init(self, geographicMapCellHistory, geographicMapCellPositionBasicArrayList):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def getMoveOutOfBuildAreaPath(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(pathsList="BasicArrayList")
    def setClosestGeographicMapCellHistory(self, pathsList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def teleportTo(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(resource="int")
    def setLoad(self, resource):
        raise NotImplementedError()
    

    # throws Exception
    def getSurroundingGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    def isSelected(self):
        raise NotImplementedError()
    

    def shouldAddWaypointFromBuilding(self):
        raise NotImplementedError()
    

    def isShowMoreCaptionStates(self):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(reason="str")
    def trackTo(self, reason):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(dx="int", dy="int")
    def trackToDXY(self, dx, dy):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(allbinaryLayer="AllBinaryLayer", cellPosition="GeographicMapCellPosition")
    def buildingChase(self, allbinaryLayer, cellPosition):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise NotImplementedError()
    

    def getTrackingEvent(self):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        raise NotImplementedError()
    

    def allStop(self):
        raise NotImplementedError()
    

    def isWaypointListEmptyOrOnlyTargets(self):
        raise NotImplementedError()
    

    # throws Exception
    def getCurrentGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise NotImplementedError()
    

    # throws Exception
    def getTopLeftGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise NotImplementedError()
    

    def getCaptionAnimationHelper(self):
        from ab.org.allbinary.animation.caption.CaptionAnimationHelperBase import CaptionAnimationHelperBase
        raise NotImplementedError()
    

    def getWaypointBehavior(self):
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        raise NotImplementedError()
    

    def getWaypointLogHelper(self):
        raise NotImplementedError()
    

    def getWaypoint2LogHelper(self):
        raise NotImplementedError()
    

    def getWaypointRunnableLogHelper(self):
        raise NotImplementedError()
# from org.allbinary.animation.caption.CaptionAnimationHelperBase import CaptionAnimationHelperBase
# from org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
# from org.allbinary.game.tracking.TrackingEvent import TrackingEvent
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.util.BasicArrayList import BasicArrayList


