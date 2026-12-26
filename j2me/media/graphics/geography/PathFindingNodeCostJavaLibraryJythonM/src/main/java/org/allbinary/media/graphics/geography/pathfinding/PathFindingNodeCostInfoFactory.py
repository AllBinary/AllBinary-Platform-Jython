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
    def _java_defaults(self):
        vars(self).setdefault("pathFindingNodeCostInfoAdjacencyList", None)

    def _init_fields(self):
        if "pathFindingNodeCostInfoAdjacencyList" not in vars(self): self.pathFindingNodeCostInfoAdjacencyList = None
    

    @java_hints(max="int")
    def __init__(self, max):
        PathFindingNodeCostInfoFactory._java_defaults(self)
        super(PathFindingNodeCostInfoFactory, self).__init__()
        PathFindingNodeCostInfoFactory._init_fields(self)
        self.pathFindingNodeCostInfoAdjacencyList = [[None] * (max) for _ in range(max)]
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", goingToGeographicMapCellPosition="GeographicMapCellPosition", geographicMapCellPosition="GeographicMapCellPosition", costFromStart="long", costToEnd="long")
    def create(self, geographicMapInterface, goingToGeographicMapCellPosition, geographicMapCellPosition, costFromStart, costToEnd):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.getInstance(goingToGeographicMapCellPosition, geographicMapCellPosition, costFromStart, costToEnd)
    

    # throws Exception
    @java_hints(goingToGeographicMapCellPosition="GeographicMapCellPosition", geographicMapCellPosition="GeographicMapCellPosition", costFromStart="long", costToEnd="long")
    def getInstance_j4(self, goingToGeographicMapCellPosition, geographicMapCellPosition, costFromStart, costToEnd):
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfo import PathFindingNodeCostInfo
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pathFindingNodeCostInfo = self.getInstance(goingToGeographicMapCellPosition, geographicMapCellPosition)
        if pathFindingNodeCostInfo is None:
            pathFindingNodeCostInfo = PathFindingNodeCostInfo(costFromStart, costToEnd)
            pathFindingNodeCostInfo.setCalculatedTotalCost()
            self.pathFindingNodeCostInfoAdjacencyList[geographicMapCellPosition.getId()][goingToGeographicMapCellPosition.getId()] = pathFindingNodeCostInfo
        else:
            pathFindingNodeCostInfo.setCostFromStart(costFromStart)
            pathFindingNodeCostInfo.setCostToEnd(costToEnd)
            pathFindingNodeCostInfo.setCalculatedTotalCost()
        return pathFindingNodeCostInfo
    

    @java_hints(goingToFromGeographicMapCellPosition="GeographicMapCellPosition", geographicMapCellPosition="GeographicMapCellPosition")
    def getInstance_j2(self, goingToFromGeographicMapCellPosition, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.pathFindingNodeCostInfoAdjacencyList[geographicMapCellPosition.getId()][goingToFromGeographicMapCellPosition.getId()]

    def getInstance(self, *args):
        implementation = PathFindingNodeCostInfoFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, PathFindingNodeCostInfoFactory)(*args)
        return super(PathFindingNodeCostInfoFactory, self).getInstance(*args)
    

    @java_hints(geographicMapInterface="BasicGeographicMap", comingFromGeographicMapCellPosition="GeographicMapCellPosition", geographicMapCellPosition="GeographicMapCellPosition")
    def getTotalCost(self, geographicMapInterface, comingFromGeographicMapCellPosition, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.getInstance(comingFromGeographicMapCellPosition, geographicMapCellPosition).totalCostP
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition


