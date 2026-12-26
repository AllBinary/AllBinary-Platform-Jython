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
from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfoFactoryBaseInterface import PathFindingNodeCostInfoFactoryBaseInterface


# Java interface
@java_inherited_overloads
class PathFindingNodeCostInfoFactoryInterface(PathFindingNodeCostInfoFactoryBaseInterface):
    

    # throws Exception
    @java_hints(comingFromGeographicMapCellPosition="GeographicMapCellPosition", geographicMapCellPosition="GeographicMapCellPosition", costFromStart="long", costToEnd="long")
    def getInstance_j4(self, comingFromGeographicMapCellPosition, geographicMapCellPosition, costFromStart, costToEnd):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise NotImplementedError()
    

    @java_hints(comingFromGeographicMapCellPosition="GeographicMapCellPosition", geographicMapCellPosition="GeographicMapCellPosition")
    def getInstance_j2(self, comingFromGeographicMapCellPosition, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise NotImplementedError()

    def getInstance(self, *args):
        implementation = PathFindingNodeCostInfoFactoryInterface.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, PathFindingNodeCostInfoFactoryInterface)(*args)
        return super(PathFindingNodeCostInfoFactoryInterface, self).getInstance(*args)
    

    @java_hints(comingFromGeographicMapCellPosition="GeographicMapCellPosition", geographicMapCellPosition="GeographicMapCellPosition")
    def getTotalCost(self, comingFromGeographicMapCellPosition, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise NotImplementedError()
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition


