# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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
# package org.allbinary.media.graphics.geography.map.racetrack

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class RaceTrackStartPointUtil(object):
    

    # throws Exception
    @staticmethod
    @java_hints(geographicMapInterface="BasicGeographicMap", pathFindingInfo="PathFindingInfo", index="int")
    def get(geographicMapInterface, pathFindingInfo, index):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode
        list_ = pathFindingInfo.getStartPathFindingNodeList()
        startPathFindingNode = list_.get(index)
        geographicMapCellPosition = startPathFindingNode.geographicMapCellPosition
        point = geographicMapCellPosition.getPoint()
        return PointFactory.getInstance().createXY(point.getX(), point.getY() + geographicMapInterface.getAllBinaryTiledLayer().getHalfCellHeight())
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode


