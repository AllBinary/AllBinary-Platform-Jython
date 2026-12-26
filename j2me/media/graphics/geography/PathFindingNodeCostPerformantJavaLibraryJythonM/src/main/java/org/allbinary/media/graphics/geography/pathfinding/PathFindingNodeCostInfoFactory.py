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
# package org.allbinary.media.graphics.geography.pathfinding

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfoFactoryBase import PathFindingNodeCostInfoFactoryBase


@java_inherited_overloads
class PathFindingNodeCostInfoFactory(PathFindingNodeCostInfoFactoryBase):
    

    @java_hints(max="int")
    def __init__(self, max):
        super(PathFindingNodeCostInfoFactory, self).__init__()
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", goingToGeographicMapCellPosition="GeographicMapCellPosition", geographicMapCellPosition="GeographicMapCellPosition", costFromStart="long", costToEnd="long")
    def create(self, geographicMapInterface, goingToGeographicMapCellPosition, geographicMapCellPosition, costFromStart, costToEnd):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pass
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", comingFromGeographicMapCellPosition="GeographicMapCellPosition", geographicMapCellPosition="GeographicMapCellPosition")
    def getTotalCost(self, geographicMapInterface, comingFromGeographicMapCellPosition, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
        geographicMapCellType = geographicMapInterface.getCellTypeAt(comingFromGeographicMapCellPosition)
        geographicMapCellType2 = geographicMapInterface.getCellTypeAt(geographicMapCellPosition)
        raceTrackGeographicMapCellType = geographicMapCellType
        raceTrackGeographicMapCellType2 = geographicMapCellType2
        return int(raceTrackGeographicMapCellType.getTravelCost()) + raceTrackGeographicMapCellType2.getTravelCost()
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType


