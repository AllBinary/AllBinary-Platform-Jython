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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class Waypoint2LogHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return Waypoint2LogHelper.instance
    

    def initRange(self, associatedAdvancedRTSGameLayer, closeRange, sensorRange):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def processPossibleTarget(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, layerInterface, anotherTargetDistance, isShorterThanCurrentTargetDistance, isCurrentTargetDestroyed):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    def processSetTarget(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, layerInterface, anotherTargetDistance):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    def processPossibleTargetCloser(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, layerInterface, anotherTargetDistance):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    def setTarget(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, layerInterface, anotherTargetDistance):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    def setTargetPath(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def setTargetPathIgnoreNewPath(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    def processWaypoint(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, targetLayer, size):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    def processWaypointTracked(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    def processWaypointTrackedVisit(self, associatedAdvancedRTSGameLayer, geographicMapCellPosition):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pass
    

    def processWaypointTrackedWithoutProgress(self, associatedAdvancedRTSGameLayer, reason):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def wander(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def targetDestroyed(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def processTargeting(self, associatedAdvancedRTSGameLayer, dx, dy):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def processTargetingNonWayPoint(self, associatedAdvancedRTSGameLayer, dx, dy):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def removeWaypoint(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, waypointLayer, reason):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    def removeWaypointList(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, list_):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    def removeWaypointClear(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def clearTarget(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def addWaypointFromUser(self, associatedAdvancedRTSGameLayer, advancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def targetMovedSoRetarget(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _Waypoint2LogHelper_instance():
    return Waypoint2LogHelper()

lazy_static(Waypoint2LogHelper, "instance", _Waypoint2LogHelper_instance)

