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
from ab.java.lang.JavaRuntimeStatic import lazy_static


class Waypoint2LogHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return Waypoint2LogHelper.instance
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", closeRange="int", sensorRange="int")
    def initRange(self, associatedAdvancedRTSGameLayer, closeRange, sensorRange):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior2="WaypointBehaviorBase", layerInterface="PathFindingLayerInterface", anotherTargetDistance="int", isShorterThanCurrentTargetDistance="bool", isCurrentTargetDestroyed="bool")
    def processPossibleTarget(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, layerInterface, anotherTargetDistance, isShorterThanCurrentTargetDistance, isCurrentTargetDestroyed):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior2="WaypointBehaviorBase", layerInterface="PathFindingLayerInterface", anotherTargetDistance="int")
    def processSetTarget(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, layerInterface, anotherTargetDistance):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior2="WaypointBehaviorBase", layerInterface="PathFindingLayerInterface", anotherTargetDistance="int")
    def processPossibleTargetCloser(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, layerInterface, anotherTargetDistance):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior2="WaypointBehaviorBase", layerInterface="PathFindingLayerInterface", anotherTargetDistance="int")
    def setTarget(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, layerInterface, anotherTargetDistance):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def setTargetPath(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior2="WaypointBehaviorBase")
    def setTargetPathIgnoreNewPath(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior2="WaypointBehaviorBase", targetLayer="PathFindingLayerInterface", size="int")
    def processWaypoint(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, targetLayer, size):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior2="WaypointBehaviorBase")
    def processWaypointTracked(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", geographicMapCellPosition="GeographicMapCellPosition")
    def processWaypointTrackedVisit(self, associatedAdvancedRTSGameLayer, geographicMapCellPosition):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", reason="str")
    def processWaypointTrackedWithoutProgress(self, associatedAdvancedRTSGameLayer, reason):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def wander(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def targetDestroyed(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", dx="int", dy="int")
    def processTargeting(self, associatedAdvancedRTSGameLayer, dx, dy):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", dx="int", dy="int")
    def processTargetingNonWayPoint(self, associatedAdvancedRTSGameLayer, dx, dy):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior2="WaypointBehaviorBase", waypointLayer="PathFindingLayerInterface", reason="str")
    def removeWaypoint(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, waypointLayer, reason):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior2="WaypointBehaviorBase", list_="BasicArrayList")
    def removeWaypointList(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior2, list_):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def removeWaypointClear(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def clearTarget(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", advancedRTSGameLayer="PathFindingLayerInterface")
    def addWaypointFromUser(self, associatedAdvancedRTSGameLayer, advancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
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

