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
# package org.allbinary.media.graphics.geography.pathfinding

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfoFactoryBaseInterface import PathFindingNodeCostInfoFactoryBaseInterface


class PathFindingNodeCostInfoFactoryBase(PathFindingNodeCostInfoFactoryBaseInterface):
    NULL_PATH_FINDING_NODE_COST_INFO_FACTORY_BASE = None
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", comingFromGeographicMapCellPosition="GeographicMapCellPosition", geographicMapCellPosition="GeographicMapCellPosition", costFromStart="long", costToEnd="long")
    def create(self, geographicMapInterface, comingFromGeographicMapCellPosition, geographicMapCellPosition, costFromStart, costToEnd):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", comingFromGeographicMapCellPosition="GeographicMapCellPosition", geographicMapCellPosition="GeographicMapCellPosition")
    def getTotalCost(self, geographicMapInterface, comingFromGeographicMapCellPosition, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition


def _PathFindingNodeCostInfoFactoryBase_NULL_PATH_FINDING_NODE_COST_INFO_FACTORY_BASE():
    return PathFindingNodeCostInfoFactoryBase()

lazy_static(PathFindingNodeCostInfoFactoryBase, "NULL_PATH_FINDING_NODE_COST_INFO_FACTORY_BASE", _PathFindingNodeCostInfoFactoryBase_NULL_PATH_FINDING_NODE_COST_INFO_FACTORY_BASE)

