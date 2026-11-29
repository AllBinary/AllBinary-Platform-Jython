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

from ab.org.allbinary.game.tick.TickableInterface import TickableInterface


class WaypointBehaviorBase(TickableInterface):

    def _init_fields(self):
        from ab.org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        if "ownedWaypointList" not in vars(self): self.ownedWaypointList = None
        self.waypointOverridesAttacking = True
        self.waypoint = WaypointBase.NULL_WAYPOINT_BASE
        self.steeringVisitorList = BasicArrayListD()
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        WaypointBehaviorBase._init_fields(self)
        self.ownedWaypointList = BasicArrayListS(1)
    

    def getName(self):
        return __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self))
    

    def isRunning(self):
        return False
    

    # throws Exception
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    def getOwnedWaypointList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.ownedWaypointList
    

    def getWaypoint(self):
        from ab.org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase
        return self.waypoint
    

    def setWaypoint(self, waypoint):
        from ab.org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase
        self.waypoint = waypoint
    

    def getSteeringVisitorList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.steeringVisitorList
    

    def getMovementLogicAsString(self):
        raise RuntimeError()
    

    def isWaypointListEmptyOrOnlyTargets(self):
        raise RuntimeError()
    

    def isInSensorRange(self, layerInterface, targetDistance):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        raise RuntimeError()
    

    def getCurrentTargetLayerInterface(self):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        raise RuntimeError()
    

    def getCurrentTargetingStateString(self):
        raise RuntimeError()
    

    def isTrackingWaypoint(self):
        raise RuntimeError()
    

    def getCurrentPathGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    def getCurrentGeographicMapCellHistory(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        raise RuntimeError()
    

    def isWaypointOverridesAttacking(self):
        return self.waypointOverridesAttacking
    

    def getNextUnvisitedPathGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    def needToMove(self):
        raise RuntimeError()
    

    def setWaypointPathsList(self, waypointPathsList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    def getWaypointPathsList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    # throws Exception
    def setTarget(self, layerInterface):
        raise RuntimeError()
    

    # throws Exception
    def setTargetWithDistance(self, layerInterface, anotherTargetDistance):
        raise RuntimeError()
    

    # throws Exception
    def clearTarget(self):
        raise RuntimeError()
    

    # throws Exception
    def updatePathOnTargetMove(self, reason):
        pass
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.game.layer.waypoint.WaypointBase import WaypointBase
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.util.BasicArrayListS import BasicArrayListS


