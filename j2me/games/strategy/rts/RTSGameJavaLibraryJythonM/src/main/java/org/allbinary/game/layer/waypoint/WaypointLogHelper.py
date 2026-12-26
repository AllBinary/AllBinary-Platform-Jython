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


class WaypointLogHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return WaypointLogHelper.instance
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", advancedRTSGameLayer="PathFindingLayerInterface")
    def onWaypointEvent(self, associatedAdvancedRTSGameLayer, advancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", advancedRTSGameLayer="PathFindingLayerInterface")
    def addWaypointFromBuilding(self, associatedAdvancedRTSGameLayer, advancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", advancedRTSGameLayer="PathFindingLayerInterface", list_="BasicArrayList")
    def addWaypointFromBuildingList(self, associatedAdvancedRTSGameLayer, advancedRTSGameLayer, list_):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", index="int", rtsLayer="CollidableDestroyableDamageableLayer", waypointName="str")
    def insertWaypoint(self, associatedAdvancedRTSGameLayer, index, rtsLayer, waypointName):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", index="int", rtsLayer="CollidableDestroyableDamageableLayer", waypointName="str", list_="BasicArrayList")
    def insertWaypointList(self, associatedAdvancedRTSGameLayer, index, rtsLayer, waypointName, list_):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", pathsList="BasicArrayList")
    def setRandomGeographicMapCellHistoryList(self, associatedAdvancedRTSGameLayer, pathsList):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def moveAwayFromBuilding(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", unitWaypointBehavior="WaypointBehaviorBase")
    def needToMove(self, associatedAdvancedRTSGameLayer, unitWaypointBehavior):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface")
    def setRandomGeographicMapCellHistory(self, associatedAdvancedRTSGameLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", existingCurrentPathGeographicMapCellPosition="GeographicMapCellPosition", currentPathGeographicMapCellPosition="GeographicMapCellPosition")
    def setCurrentPathGeographicMapCellPosition(self, associatedAdvancedRTSGameLayer, existingCurrentPathGeographicMapCellPosition, currentPathGeographicMapCellPosition):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pass
    

    @java_hints(associatedAdvancedRTSGameLayer="PathFindingLayerInterface", existingNextUnvisitedPathGeographicMapCellPosition="GeographicMapCellPosition", nextUnvisitedPathGeographicMapCellPosition="GeographicMapCellPosition")
    def setNextUnvisitedPathGeographicMapCellPosition(self, associatedAdvancedRTSGameLayer, existingNextUnvisitedPathGeographicMapCellPosition, nextUnvisitedPathGeographicMapCellPosition):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pass
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _WaypointLogHelper_instance():
    return WaypointLogHelper()

lazy_static(WaypointLogHelper, "instance", _WaypointLogHelper_instance)

