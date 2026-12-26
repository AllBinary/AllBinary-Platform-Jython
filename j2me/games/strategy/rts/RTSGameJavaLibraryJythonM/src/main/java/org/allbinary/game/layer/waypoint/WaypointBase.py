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
from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface


class WaypointBase(EventListenerInterface):
    NULL_WAYPOINT_BASE = None

    def _init_fields(self):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.connectedWaypointList = BasicArrayListD()
        if "sound" not in vars(self): self.sound = None
        self.allBinaryGameLayerManagerP = AllBinaryGameLayerManager.getNullInstance()
    

    @java_hints(sound="Sound")
    def __init__(self, sound):
        from ab.org.allbinary.media.audio.Sound import Sound
        WaypointBase._init_fields(self)
        self.sound = sound
    

    def getSound(self):
        from ab.org.allbinary.media.audio.Sound import Sound
        return self.sound
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def setAllBinaryGameLayerManager(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        self.allBinaryGameLayerManagerP = allBinaryGameLayerManager
    

    def getConnectedWaypointList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.connectedWaypointList
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    # throws Exception
    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def getPathFindingInfo(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        raise RuntimeError()
    

    # throws Exception
    @java_hints(geographicMapCellPosition="GeographicMapCellPosition", pathFindingInfo="PathFindingInfo", multipassState="MultipassState")
    def getPathsList(self, geographicMapCellPosition, pathFindingInfo, multipassState):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.pathfinding.MultipassState import MultipassState
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    # throws Exception
    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def getPathsListRunnable(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    # throws Exception
    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def getPathsListFromCacheOnly(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    # throws Exception
    @java_hints(unitLayer="PathFindingLayerInterface")
    def visit(self, unitLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def reset(self):
        pass
    

    def getType(self):
        return 0
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.media.audio.NoSound import NoSound
# from org.allbinary.media.audio.Sound import Sound
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.pathfinding.MultipassState import MultipassState
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _WaypointBase_NULL_WAYPOINT_BASE():
    from ab.org.allbinary.media.audio.NoSound import NoSound
    return WaypointBase(NoSound.getInstance())

lazy_static(WaypointBase, "NULL_WAYPOINT_BASE", _WaypointBase_NULL_WAYPOINT_BASE)

