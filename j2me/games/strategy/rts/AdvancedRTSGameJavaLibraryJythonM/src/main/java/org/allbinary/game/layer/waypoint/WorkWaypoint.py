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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.waypoint.Waypoint import Waypoint


@java_inherited_overloads
class WorkWaypoint(Waypoint):
    ID = None
    

    @java_hints(ownerLayer="PathFindingLayerInterface")
    def __init__(self, ownerLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.media.audio.WorkSound import WorkSound
        super(WorkWaypoint, self).__init__(ownerLayer, WorkSound.getInstance())
    

    # throws Exception
    @java_hints(unitLayer="UnitLayer")
    def visit(self, unitLayer):
        from ab.org.allbinary.game.layer.RTSLayer import RTSLayer
        from ab.org.allbinary.game.layer.geological.resources.GeologicalGeographicMapCellPosition import GeologicalGeographicMapCellPosition
        from ab.org.allbinary.game.layer.geological.resources.GeologicalResource import GeologicalResource
        from ab.org.allbinary.game.layer.unit.UnitLayer import UnitLayer
        from ab.org.allbinary.game.layer.unit.UnitWaypointBehavior import UnitWaypointBehavior
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        if unitLayer.getGroupInterface()[0] != self.ownerLayer.getGroupInterface()[0]:
            return
        size = self.getConnectedWaypointList().size()
        if size > 0:
            occupyList = self.ownerLayer.getGeographicMapCellPositionArea().getOccupyingGeographicMapCellPositionList()
            outOfResources = True
            geologicalGeographicMapCellPosition = None
            geologicalResource = None
            index = occupyList.size()
            while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
                geologicalGeographicMapCellPosition = occupyList.get(index)
                geologicalResource = geologicalGeographicMapCellPosition.getGeologicalResource()
                if geologicalResource.getTotal() >= 1:
                    outOfResources = False
                    maxResourceLoad = int(unitLayer.getMaxResourceLoad())
                    geologicalResource.remove(maxResourceLoad)
                    unitLayer.setLoad(maxResourceLoad)
            waypointInfoHudPaintable = self.ownerLayer.getHudPaintable()
            if self.ownerLayer is waypointInfoHudPaintable.getRtsLayer():
                waypointInfoHudPaintable.updateSelectionInfo()
            if not (outOfResources):
                unitWaypointBehavior = unitLayer.getWaypointBehavior()
                rtsLayer = None
                while self.getConnectedWaypointList().size() > 0:
                    rtsLayer = self.getConnectedWaypointList().get(0)
                    if java_predicate(rtsLayer, "isDestroyed"):
                        self.getConnectedWaypointList().remove(rtsLayer)
                    else:
                        unitWaypointBehavior.insertWaypoint(0, rtsLayer)
                        break
    

    def getType(self):
        return 2
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.game.layer.RTSLayer import RTSLayer
# from org.allbinary.game.layer.geological.resources.GeologicalGeographicMapCellPosition import GeologicalGeographicMapCellPosition
# from org.allbinary.game.layer.geological.resources.GeologicalResource import GeologicalResource
# from org.allbinary.game.layer.unit.UnitLayer import UnitLayer
# from org.allbinary.game.layer.unit.UnitWaypointBehavior import UnitWaypointBehavior
# from org.allbinary.media.audio.WorkSound import WorkSound
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory


def _WorkWaypoint_ID():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(25)

lazy_static(WorkWaypoint, "ID", _WorkWaypoint_ID)

